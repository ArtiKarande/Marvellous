#Accept 1 no. and prints binary equivalent

def binaryCheck(Number):
    binary = ""

    while Number > 0:
        rem = Number % 2
        binary = str(rem) + binary
        Number = Number // 2

    print("Binary equivalent is:", binary)

def main():
    num = int(input("Enter Number : "))
    binaryCheck(num)

if __name__ == "__main__":
    main()