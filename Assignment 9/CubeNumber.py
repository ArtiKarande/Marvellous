#write a program which accepts 1 no. and prints cube of that number

def DisplayCube(value):
    Ans = value * value * value
    print("Cube of number is : ", Ans)

def main():
    no1 = int(input("Enter Number : "))

    DisplayCube(no1)

if __name__ == "__main__":
    main()
