#Accept redius of circle and print area of circle

def AreaOfCircle(Radius):
    Area = 3.14 * Radius * Radius
    print("Area of circle is : ", Area)


def main():
    radius = int(input("Enter Radius : "))
    AreaOfCircle(radius)

if __name__ == "__main__":
    main()