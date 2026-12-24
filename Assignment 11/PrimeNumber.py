# accept 1 number and check weather it is prime or not

def CheckPrimeNumber(number):
    for i in range(2, number + 1):
        if (number % 2 == 0):
            print("It is not prime number : ", number)
            break
    else:
        print("It is prime number : ", number)    


def main():
    num = int(input("Enter Number : "))
    CheckPrimeNumber(num)

if __name__ == "__main__":
    main()