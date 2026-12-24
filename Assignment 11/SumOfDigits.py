# accept 1 number and prints sum of digits
# 123 -> 6

def SumOfDigits(number):
    
    sum = 0

    while number > 0:
      digit = number % 10
      sum = sum + digit
      number = number // 10

    print("Sum of digits:", sum)


def main():
    num = int(input("Enter Number : "))
    SumOfDigits(num)

if __name__ == "__main__":
    main()