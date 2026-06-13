class ReturnSignal(Exception):
    def __init__(self, value: int):
        self.value = value
        super().__init__(str(value))
