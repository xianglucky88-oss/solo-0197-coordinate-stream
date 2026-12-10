# Coordinate Stream 算法规格

输入为 Matrix Market 坐标格式字节块。支持 integer、real 和 pattern，以及 general、symmetric 和 skew-symmetric；反映三角镜像关系的记录须在下三角。实数标准写法按 Fraction 精确合并，零和项不保留。错误含行号和稳定代码。最终 CSR 列按行有序，适用于矩阵向量乘和转置。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `coordinatestream/blocks.py` | 实现 `split` 对应的运算。 |
| `coordinatestream/contract.py` | 实现 `Limits` 对应的运算。 |
| `coordinatestream/coordinates.py` | 实现 `parse_entry` 对应的运算。 |
| `coordinatestream/dense.py` | 实现 `dense` 对应的运算。 |
| `coordinatestream/diagonal.py` | 实现 `diagonal` 对应的运算。 |
| `coordinatestream/expansion.py` | 实现 `coordinates` 对应的运算。 |
| `coordinatestream/faults.py` | 实现 `MatrixError` 对应的运算。 |
| `coordinatestream/header.py` | 实现 `Header`、`parse_header` 对应的运算。 |
| `coordinatestream/identity.py` | 实现 `fingerprint` 对应的运算。 |
| `coordinatestream/ingestion.py` | 实现 `Ingestion` 对应的运算。 |
| `coordinatestream/integer.py` | 实现 `parse_int` 对应的运算。 |
| `coordinatestream/lexical.py` | 实现 `tokens` 对应的运算。 |
| `coordinatestream/linebreaks.py` | 实现 `Lines` 对应的运算。 |
| `coordinatestream/mirror.py` | 实现 `expand` 对应的运算。 |
| `coordinatestream/offsets.py` | 实现 `row_offsets` 对应的运算。 |
| `coordinatestream/packing.py` | 实现 `pack` 对应的运算。 |
| `coordinatestream/partition.py` | 实现 `slice_rows` 对应的运算。 |
| `coordinatestream/product.py` | 实现 `multiply` 对应的运算。 |
| `coordinatestream/reading.py` | 实现 `read` 对应的运算。 |
| `coordinatestream/real.py` | 实现 `parse_real` 对应的运算。 |
| `coordinatestream/records.py` | 实现 `Records` 对应的运算。 |
| `coordinatestream/scalar.py` | 实现 `parse_value` 对应的运算。 |
| `coordinatestream/serialize.py` | 实现 `write_integer` 对应的运算。 |
| `coordinatestream/sizes.py` | 实现 `Size`、`parse_size` 对应的运算。 |
| `coordinatestream/slicing.py` | 实现 `row` 对应的运算。 |
| `coordinatestream/sparse.py` | 实现 `CSR` 对应的运算。 |
| `coordinatestream/stacking.py` | 实现 `stack_rows` 对应的运算。 |
| `coordinatestream/statistics.py` | 实现 `describe` 对应的运算。 |
| `coordinatestream/streaming.py` | 实现 `MatrixStream` 对应的运算。 |
| `coordinatestream/summation.py` | 实现 `CoordinateSums` 对应的运算。 |
| `coordinatestream/symmetry.py` | 实现 `symmetry` 对应的运算。 |
| `coordinatestream/transpose.py` | 实现 `transpose` 对应的运算。 |

## 外部归并与复数稀疏导入

坐标流按有限累积条目数溢写，有限路数外部归并并精确消重；复有理输入支持 Hermitian 共轭镜像。

最终 CSR 内存跟随保留坐标增长，临时磁盘配额独立限制；输入失败和超限均清理。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m coordinatestream.demo spill_coalesce` | 溢写后跨归并批次精确合并坐标 |
| `python3 -m coordinatestream.demo enforce_disk_budget` | 可观测磁盘配额终止 |
| `python3 -m coordinatestream.demo import_hermitian` | Hermitian 摄取生成精确镜像 |
| `python3 -m coordinatestream.demo fail_late_without_spills` | 晚到错误清除全部私有溢写段 |

| 模块 | 职责 |
| --- | --- |
| `coordinatestream/complex_exact.py` | 定义由两个有理数构成的精确复标量 |
| `coordinatestream/external.py` | 驱动外存导入与最终 CSR 装配 |
| `coordinatestream/external_runs.py` | 管理溢写、归并和临时容量 |
| `coordinatestream/run_codec.py` | 编码稀疏归并段中的坐标和精确标量 |
