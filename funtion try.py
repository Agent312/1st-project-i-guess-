def mult(a,b):
    return a*b

def add(a,b): 
    return a+b

def sub(a,b):
    return a-b

def main():
    print("input your numbers")
    a = float(input("first number: "))
    b = float(input("second number: "))

    while True:
        print("choose your calculator function:")
        inp_f = input("1. Multiplication | 2. Addition | 3. Subtraction: ")

        if inp_f == '1':
            result = mult(a, b)
            break
        elif inp_f == '2':
            result = add(a, b)
            break
        elif inp_f == '3':
            result = sub(a, b)
            break
        else:
            print("Invalid choice. Please select from 1-3.\n")

    print("Result:", result)

main()
