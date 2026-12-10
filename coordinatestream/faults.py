class MatrixError(ValueError):
    def __init__(self, line, code, detail):
        super().__init__(f'line {line}: {code}: {detail}')
        self.line, self.code = line, code
