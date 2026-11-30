
stack = []

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        x = int(input("Enter element: "))
        stack.append(x)
        print("Element pushed")

    elif ch == 2:
        if len(stack) == 0:
            print("Stack is empty")
        else:
            print("Deleted:", stack.pop())

    elif ch == 3:
        print("Stack:", stack)

    elif ch == 4:
        break

    else:
        print("Invalid choice")
