#write a program which accepts 1 no. and prints square of that number

def DisplaySquare(value):
    Ans = value * value
    print("Square of number is : ", Ans)

def main():
    no1 = int(input("Enter Number : "))

    DisplaySquare(no1)

if __name__ == "__main__":
    main()