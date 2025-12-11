# It is the main file from were the code is started you have to run 
# this file if you run any other file code will not work

from password import register, login

print("Wellcome to PyTechCollage")

print("please first login to continue.")

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")
