#write a program which contains one function ChkGreater()
#that accept 2 no. and print greater no.

def ChkGreater(no1, no2):
    if(no1 > no2):
        print("Greater number is : ", no1)
    else:
        print("Greater number is : ", no2)   

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    ChkGreater(no1, no2)

if __name__ == "__main__":
    main()