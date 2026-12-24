# accept 2 numbers and prints Add, sub, Div, multiplication / not

def CRUDOperation(number1, number2):
    Answer1 = number1 + number2
    Answer2 = number1 - number2
    Answer3 = number1 / number2
    Answer4 = number1 * number2

    print("Addition is : ", Answer1);
    print("Substraction is : ", Answer2);
    print("Division is : ", Answer3);
    print("Multiplication is : ", Answer4);

def main():
    num1 = int(input("Enter first Number : "))
    num2 = int(input("Enter second Number : "))

    CRUDOperation(num1, num2)

if __name__ == "__main__":
    main()