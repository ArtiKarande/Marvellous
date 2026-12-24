# accept 1 number and print its factors

def Factor(number):
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)
            
def main():
    num = int(input("Enter Number : "))
    Factor(num)

if __name__ == "__main__":
    main()