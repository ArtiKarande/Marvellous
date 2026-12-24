# accept 1 character and checks whether it is vowels / not

def CheckVowels(letter):
    if letter in 'aeiouAEIOU':
      print(letter, "is a Vowel")
    else:
       print(letter, "is not a Vowel")


def main():
    letter = input("Enter Character : ")
    CheckVowels(letter)

if __name__ == "__main__":
    main()