# Coordinate Stream

把任意切块的 Matrix Market 坐标流归并成 CSR，保留形状、对称镜像、重复项及行号错误契约。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q coordinatestream
python3 -m coordinatestream.demo all
```

## Python 接口

```python
from coordinatestream import multiply, read
data = b'%%MatrixMarket matrix coordinate integer general\n2 3 1\n1 3 7'
matrix = read(data[i:i+3] for i in range(0, len(data), 3))
assert multiply(matrix, (1, 2, 3)) == (21, 0)
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m coordinatestream.demo chunks` | 处理 CRLF、末行无换行及任意块边界 |
| `python3 -m coordinatestream.demo parse` | 头部、尺寸和记录的计数及行号 |
| `python3 -m coordinatestream.demo symmetric` | 按下三角派生镜像及斜对称处理 |
| `python3 -m coordinatestream.demo coalesce` | 重复坐标有理精确合并及零值移除 |
| `python3 -m coordinatestream.demo csr` | CSR 结构可计算乘积、转置和行访问 |
| `python3 -m coordinatestream.demo invalid` | 拒绝超尺寸、超行长和截断输入 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。

## 外部归并与复数稀疏导入

坐标流按有限累积条目数溢写，有限路数外部归并并精确消重；复有理输入支持 Hermitian 共轭镜像。

最终 CSR 内存跟随保留坐标增长，临时磁盘配额独立限制；输入失败和超限均清理。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m coordinatestream.demo spill_coalesce` | 溢写后跨归并批次精确合并坐标 |
| `python3 -m coordinatestream.demo enforce_disk_budget` | 可观测磁盘配额终止 |
| `python3 -m coordinatestream.demo import_hermitian` | Hermitian 摄取生成精确镜像 |
| `python3 -m coordinatestream.demo fail_late_without_spills` | 晚到错误清除全部私有溢写段 |
