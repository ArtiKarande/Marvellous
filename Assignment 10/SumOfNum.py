# accept 1 no. and print sum of first N natural numbers

def SumOfNum(value):
    sum = 0
    for i in range(1,value + 1):
      sum = sum + i
    print (sum)

def main():
    num = int(input("Enter Number : "))
    SumOfNum(num)

if __name__ == "__main__":
    main()