# accept 1 number and print in reverse order
# 5 -> 5 4 3 2 1 

def DecendingOrder(number):
    for i in range(number, 0, -1):
        print(i, end=" ")

def main():
    num = int(input("Enter Number : "))
    DecendingOrder(num)

if __name__ == "__main__":
    main()