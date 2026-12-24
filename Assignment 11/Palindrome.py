# Palindrome:
# 121

def CheckPalindrome(number):
    temp = number
    rev = 0

    while number > 0:
        digit = number % 10
        rev = rev * 10 + digit
        number = number // 10

    if temp == rev:
        print(temp, "is a Palindrome Number")
    else:
        print(temp, "is not a Palindrome Number")

def main():
    num = int(input("Enter Number : "))
    CheckPalindrome(num)
    
if __name__ == "__main__":
    main()