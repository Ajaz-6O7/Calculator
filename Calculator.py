while True:
    user_input = input("Input: ")

    parts = user_input.split()

    x = float(parts[0])
    operator = parts[1]
    y = float(parts[2])

    match operator:
        case "/":
            if(y != 0):
                ans = x/y

            else:
                ans = "error"

        case "*":
            ans = x*y

        case "+":
            ans = x + y

        case "-":
            ans = x - y

        case _:
            ans = "error"

    print("Answer: " + str(ans))
