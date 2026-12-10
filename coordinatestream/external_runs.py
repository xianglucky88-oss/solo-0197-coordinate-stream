from contextlib import ExitStack
from dataclasses import dataclass
from heapq import merge
from itertools import groupby
from pathlib import Path

from .run_codec import decode_records, encode_record
from .summation import CoordinateSums


@dataclass(frozen=True)
class SpillLimits:
    entries: int = 4096
    fan_in: int = 8
    disk_bytes: int = 128 * 1024 * 1024

    def __post_init__(self):
        if (any(type(value) is not int for value in vars(self).values())
                or self.entries < 1 or not 2 <= self.fan_in <= 64 or self.disk_bytes < 0):
            raise ValueError('invalid external merge limits')


class SpillLimit(ValueError):
    pass


@dataclass(frozen=True)
class MergeStats:
    initial_runs: int
    merges: int
    peak_disk_bytes: int
    peak_buffer_entries: int


class ExternalRuns:
    """Sorted partitions with bounded merge fan-in and checked concurrent spill bytes."""

    def __init__(self, location, limits):
        self.location = Path(location)
        self.limits = limits
        self.buffer = CoordinateSums()
        self.levels = []
        self.serial = self.bytes = self.peak_bytes = self.peak_entries = 0
        self.initial_runs = self.merges = 0

    def add(self, row, col, value):
        self.buffer.add(row, col, value)
        size = len(self.buffer.values)
        self.peak_entries = max(self.peak_entries, size)
        if size == self.limits.entries:
            self.flush()

    def _write(self, rows):
        path = self.location / f'{self.serial}.run'
        self.serial += 1
        size = 0
        try:
            with path.open('xb') as target:
                for row in rows:
                    record = encode_record(*row)
                    if self.bytes + len(record) > self.limits.disk_bytes:
                        raise SpillLimit('external merge exceeds spill byte cap')
                    target.write(record)
                    size += len(record)
                    self.bytes += len(record)
                    self.peak_bytes = max(self.peak_bytes, self.bytes)
        except BaseException:
            self.bytes -= size
            path.unlink(missing_ok=True)
            raise
        return path, size

    def _coalesced(self, runs):
        with ExitStack() as stack:
            inputs = [decode_records(stack.enter_context(path.open('rb'))) for path, _ in runs]
            ordered = merge(*inputs, key=lambda entry: entry[:2])
            for (row, col), rows in groupby(ordered, key=lambda entry: entry[:2]):
                total = sum(value for _, _, value in rows)
                if total:
                    yield row, col, total

    def _consolidate(self, runs):
        with ExitStack() as stack:
            source = self._coalesced(runs)
            stack.callback(source.close)
            target = self._write(source)
        for path, size in runs:
            path.unlink()
            self.bytes -= size
        self.merges += 1
        return target

    def flush(self):
        if not self.buffer.values:
            return
        run = self._write(self.buffer.ordered())
        self.buffer = CoordinateSums()
        self.initial_runs += 1
        level = 0
        while level < len(self.levels):
            entries = self.levels[level]
            entries.append(run)
            if len(entries) < self.limits.fan_in:
                return
            run = self._consolidate(entries)
            entries.clear()
            level += 1
        self.levels.append([run])

    def ordered(self):
        if not self.initial_runs:
            yield from self.buffer.ordered()
            return
        self.flush()
        runs = [run for level in self.levels for run in level]
        while len(runs) > self.limits.fan_in:
            runs.append(self._consolidate(runs[:self.limits.fan_in]))
            del runs[:self.limits.fan_in]
        yield from self._coalesced(runs)

    def stats(self):
        return MergeStats(self.initial_runs, self.merges, self.peak_bytes, self.peak_entries)
