# Stack-based postfix calculator (DSA example)

expression = input("Enter postfix expression (space-separated): ")
stack = []

for token in expression.split():
    if token.lstrip("+-").isdigit():
        stack.append(int(token))
    elif len(stack) >= 2:
        right = stack.pop()
        left = stack.pop()

        if token == "+":
            stack.append(left + right)
        elif token == "-":
            stack.append(left - right)
        elif token == "*":
            stack.append(left * right)
        elif token == "/":
            stack.append(left // right)
        else:
            raise ValueError(f"Unknown operator: {token}")
    else:
        raise ValueError("Invalid postfix expression")

if len(stack) != 1:
    raise ValueError("Invalid postfix expression")

print("Result:", stack[0])
