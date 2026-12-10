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
