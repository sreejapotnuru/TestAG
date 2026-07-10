from main import greet, add

def test_greet():
    assert greet("World") == "Hello, World! Welcome to Antigravity."

def test_add():
    assert add(2, 3) == 5

if __name__ == "__main__":
    test_greet()
    test_add()
    print("All tests passed successfully!")
