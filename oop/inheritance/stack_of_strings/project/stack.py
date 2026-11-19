class Stack:
    def __init__(self):
        self.data: list = []

    def push(self, element):
        if isinstance(element, str):
            self.data.append(element)

    def pop(self):
        if not self.is_empty():
            return self.data.pop()

    def top(self):
        if not self.is_empty():
            return self.data[-1]

    def is_empty(self):
        if not self.data:
            return True
        return False

    def __str__(self) -> str:
        result = [el for el in reversed(self.data)]
        return f'[{", ".join(result)}]'

