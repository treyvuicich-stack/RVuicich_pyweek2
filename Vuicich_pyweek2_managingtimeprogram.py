# Ask for the user's name
name = input("Enter your name: ")

# Check if the name is "Trey"
if name == "Trey":
    print("Access granted")
else:
    # Ask for a password if the name is not Trey
    password = input("Enter password: ")

    # Check the password
    if password == "12345":
        print("Access granted")
    else:
        print("Error")
