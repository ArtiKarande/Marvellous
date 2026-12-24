# accept 1 number and print number starting from 1
# 5 => 1 2 3 4 5 

def AsendingOrder(number):
    for i in range(1, number + 1):
        print(i, end=" ")


def main():
    num = int(input("Enter Number : "))
    AsendingOrder(num)

if __name__ == "__main__":
    main()