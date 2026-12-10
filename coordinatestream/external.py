from contextlib import closing
from dataclasses import dataclass
from tempfile import TemporaryDirectory

from .contract import Limits
from .external_runs import ExternalRuns, MergeStats, SpillLimits
from .ingestion import Ingestion
from .linebreaks import Lines
from .sparse import CSR


@dataclass(frozen=True)
class Imported:
    matrix: CSR
    statistics: MergeStats


def read_external(chunks, limits=Limits(), spills=SpillLimits(), *, directory=None):
    """Import unordered coordinates with capped intermediate storage and exact coalescing.

    Final CSR memory scales with retained coordinates; the input accumulator,
    active merge fan-in and temporary bytes are controlled independently.
    """
    with TemporaryDirectory(prefix='coordinates-', dir=directory) as private:
        runs = ExternalRuns(private, spills)
        parser = Ingestion(limits, sums=runs)
        lines = Lines(limits.line_bytes)
        for chunk in chunks:
            for line, data in lines.feed(chunk):
                parser.accept(line, data)
        for line, data in lines.finish():
            parser.accept(line, data)
        height, width = parser.finish_shape()
        offsets, columns, values = [0], [], []
        with closing(runs.ordered()) as entries:
            for row, col, value in entries:
                while len(offsets) <= row:
                    offsets.append(len(columns))
                columns.append(col)
                values.append(value)
        offsets.extend([len(columns)] * (height + 1 - len(offsets)))
        return Imported(CSR((height, width), tuple(offsets), tuple(columns), tuple(values)), runs.stats())
