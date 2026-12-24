# accept 1 no. and print factorial of that number

def Factorial(value):
    fact = 1
    for i in range(1,value + 1):
      fact = fact * i
    print (fact)

def main():
    num = int(input("Enter Number : "))
    Factorial(num)

if __name__ == "__main__":
    main()