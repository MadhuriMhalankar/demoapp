def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

if __name__ == "__main__":
    print("1. Add")
    print("2. Subtract")

    # 🔒 Hardcoded values (no user input)
    choice = "1"   # 1 = Add, 2 = Subtract
    n1 = 10
    n2 = 5

    if choice == "1":
        print("Result:", add(n1, n2))
    elif choice == "2":
        print("Result:", subtract(n1, n2))
    else:
        print("Invalid choice")

