#write a program which accepts 1 no. and check whether it is 
#divisible by 3 and 5 

def CheckDivisible(value):
    if (value % 3 == 0 and value % 5 == 0):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

def main():
    no1 = int(input("Enter Number : "))
    CheckDivisible(no1)

if __name__ == "__main__":
    main()