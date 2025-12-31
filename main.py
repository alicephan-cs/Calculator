import art
print(art.logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

while True:
    print(art.logo)
    continue_current_cal = True
    first_number = float(input("What is the first number?: "))

    while continue_current_cal:
        for op in operations:
            print(op)
        operator = input("Pick an operation: ")
        if operator not in operations:
            print("Only choose from the list")
        else:
            next_number = float(input("What is the next number? "))
            result = operations[operator](first_number, next_number)
            print(f"{first_number} {operator} {next_number} = {result}")

            check_continue = input(f"Type \'y\' to continue calculating with {result}, or type \'n\' to start a new calculation: ")
            if check_continue == "n":
                continue_current_cal = False
            else:
                first_number = result