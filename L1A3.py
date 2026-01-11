print("Select your ride:")
print("1. Bike")
print("2. Car")

# take input of number 1 or 2
choice = int(input("Enter your choice: "))

# User entering option 1
if choice == 1:     # condition 1 outer if statement
    print("What type of bike?")
    print("1. Scotty")
    print("2. Scooter")

    # Condition for selecting the type of bike
    choice2 = int(input("Enter your choice: "))
    if choice2 == 1:     # inner if statement
        print("You have selected Scotty")
    else:
        print("You have selected Scooter")

# User entering option 2
elif choice == 2:    # outer elif statement
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")

    choice3 = int(input("Enter your choice: "))

    # Condition for selecting the type of car
    if choice3 == 1:   # inner if statement
        print("You have selected Sedan")
    else:
        print("You have selected XUV")

# Outer else statement
else:
    print("Wrong choice!")
