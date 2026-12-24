#Accept length and width of rectangle and print area

def Area(Length, Width):
    area = Length * Width
    print(area)


def main():
    length = float(input("Enter Length : "))
    width = float(input("Enter Width : "))

    Area(length, width)

if __name__ == "__main__":
    main()