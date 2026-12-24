# accept 1 no. and prints all ODD number till that number

def OddNumber(value):
    
    for i in range(1,value + 1):
      if(i % 2 != 0):
          print(i)

def main():
    num = int(input("Enter Number : "))
    OddNumber(num)

if __name__ == "__main__":
    main()