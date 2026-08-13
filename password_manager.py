import random
import string

passwords = {}

# Load existing passwords
try:
    with open("passwords.txt") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except:
    pass


# Generate random password
def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password


# Main program
while True:

    print("\n----- Personal Password Manager -----")
    print("1. Save Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Save Generated Password")
    print("5. Exit")

    choice = input("Enter your Choice: ")

   
    if choice == "1":

        site = input("Enter website Name: ")
        pwd = input("Enter Password: ")

        passwords[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Password Saved!!")


  
    elif choice == "2":

        if not passwords:
            print("No Data Found!!")

        else:
            for site, pwd in passwords.items():
                print(site, ":", pwd)


    
    elif choice == "3":

        pwd = generate_password()

        print("Generated Password:", pwd)



    elif choice == "4":

        site = input("Enter website Name: ")

        pwd = generate_password()

        passwords[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Generated Password:", pwd)
        print("Password Saved!!")


    # 5. Exit
    elif choice == "5":

        print("Okay Byee 👋")
        break


    else:
        print("Invalid input")