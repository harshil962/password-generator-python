import string
import random

if __name__ == "__main__":
    s1 = string.ascii_lowercase
    s2 = string.ascii_uppercase 
    s3 = string.digits
    s4 = string.punctuation

    plen = input("Enter password length:\n")
    if not plen.isdigit():
        print("Invalid input! Please enter numbers only.")
    else:
        plen = int(plen)
        if plen <= 0:
            print("Password length must be greater than 0.")
        else:
            s = []
            s.extend(list(s1))
            s.extend(list(s2))
            s.extend(list(s3))
            s.extend(list(s4))

            if plen > len(s):
                print("Password length too large.")
            else:
                print("Your password is :")
                print("".join(random.sample(s, plen)))
