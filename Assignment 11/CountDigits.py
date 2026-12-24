# accept 1 number and prints count of digits in that number
# 7521 -> 4

#logic part
def CountDigits(number):
    count = 0
    while number > 0:
        number = number // 10
        count = count + 1

    print("Total number of digits:", count)

def main():
    num = int(input("Enter Number : "))
    CountDigits(num)

if __name__ == "__main__":
    main()