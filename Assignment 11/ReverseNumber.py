# accept 1 number and prints reverse of that no.
# 123 -> 321

def ReverseNumber(number):
    rev = 0

    while number > 0:
        digit = number % 10
        rev = rev * 10 + digit
        number = number // 10

    print("Reverse number is: ", rev)    


def main():
    num = int(input("Enter Number : "))
    ReverseNumber(num)

if __name__ == "__main__":
    main()