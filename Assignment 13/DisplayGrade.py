#Accept marks and display grade.
# >= 75 -> distinction
# >= 60 -> First class
# >= 50 -> Second class
# < 50  -> fail

def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Grade is : Distinction")
    elif(Marks >= 60):
        print("Grade is : First class")
    elif(Marks >= 50):
        print("Grade is : Second class")
    else:
        print("Fail")        

def main():
    marks = int(input("Enter Marks : "))
    DisplayGrade(marks)

if __name__ == "__main__":
    main()