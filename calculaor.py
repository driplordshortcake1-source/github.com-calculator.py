CYAN = "\033[96m"
RESET = "\033[0m"
art = """
+--------------------+
WORK OF OWUSU EMMANUEL 
2 ARTS 12
PROJECT OF ARTS12
+-------------------+

"""
print(CYAN + art + RESET)

# CALCULATOR CODE 
while True:
    try:
        first = float(input("enter first digit: "))
        op = input("enter operator (+,-,/,*): ")
        last = float(input("enter second digit: "))

        if op == "+":
            result = first + last
            print(f"Answer: {result}")

        elif op == "-":
            result = first - last
            print(f"Answer: {result}")

        elif op == "/":
            if last == 0:
                print("CAN'T DIVIDE BY ZERO")
                continue
            else:
                result = first / last
                print(f"Answer: {result}")

        elif op == "*":
            result = first * last
            print(f"Answer: {result}")
        
        else:
            print("Invalid operator! Use +, -, /, *")
            continue

        # Ask if user wants to continue
        again = input("Do you want to calculate again? (yes/no): ").lower()
        if again != "no":
            print("Thank you! Project by Owusu Emmanuel")
            break

    except ValueError:
        print("Please enter only numbers!")