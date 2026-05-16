history = []

while True:
    expression = input("Enter expression (or 'exit'): ")

    if expression.lower() == "exit":
        print("Calculator closed.")
        break

    allowed = "0123456789+-*/%.() "

    is_valid = True
    for char in expression:
        if char not in allowed:
            is_valid = False
            break

    if not is_valid:
        print("Invalid characters used!")
        continue

    try:
        result = eval(expression)
        print("Result:", result)

        history.append(f"{expression} = {result}")

        print("\n--- History ---")
        for item in history:
            print(item)

    except:
        print("Error in expression!")