def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return f"{x} cannot be divivded by 0"
    return x / y

def test():
    print("Hello World")
    return "Ran Successfully"

if __name__ == "__main__":
    print(test())