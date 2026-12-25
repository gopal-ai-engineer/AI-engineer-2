#main.py file for Calculator.py import

import calculate as cal

def get_postive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >0:
                return value
        except ValueError:
            pass
        print("Invalid input.Enter a number greater than zero.")    

def main():
    a = get_postive_int("Enter 'a' value greater than zero : ")
    b = get_postive_int("Enter 'b' value greater than zero : ")

    print("Addition of 'a' and 'b':  "  , cal.addition(a, b))
    print("Subtraction of 'a' and 'b':  ", cal.subtract(a, b))
    print("Multiplication of 'a' and 'b':  ", cal.multiplication(a, b))
    print("Division of 'a' and 'b':  ", cal.division(a, b))

if __name__ == '__main__':
    main()
