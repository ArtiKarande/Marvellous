# accept 1 no. and print all even number till that number

def EvenNumber(value):
    
    for i in range(1,value + 1):
      if(i % 2 == 0):
          print(i)

def main():
    num = int(input("Enter Number : "))
    EvenNumber(num)

if __name__ == "__main__":
    main()