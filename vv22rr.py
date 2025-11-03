class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop() if self.items else None
    def empty(self):
        return len(self.items) == 0

def convert(number, base):
    digits = "0123456789ABCDEF"
    stack = Stack()
    while number > 0:
        stack.push(number % base)
        number //= base
    result = ""
    while not stack.empty():
        result += digits[stack.pop()]
    return result or "0"

num = int(input("Введіть число у десятковій системі: "))
print(f"Двійкова: {convert(num, 2)}")
print(f"Вісімкова: {convert(num, 8)}")
