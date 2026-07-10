def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Antigravity."

def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    print(greet("Developer"))
    print(f"2 + 3 = {add(2, 3)}")
