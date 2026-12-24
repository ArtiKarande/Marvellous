#Accept 1 no. and check perfect or not.

def CheckPerfectNumber(Number):
    sum = 0

    for i in range(1, Number):
        if Number % i == 0:
            sum = sum + i

    if sum == Number:
         print(Number, "is a Perfect Number")
    else:
        print(Number, "is not a Perfect Number")

def main():
    num = int(input("Enter Number : "))
    CheckPerfectNumber(num)

if __name__ == "__main__":
    main()