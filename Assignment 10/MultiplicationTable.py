# accept 1 no. and print multiplication of table 

def multiplicationTable(num):
    for i in range(1,11,1):
        print(num * i)


def main():
    num = int(input("Enter Number : "))
    multiplicationTable(num)

if __name__ == "__main__":
    main()