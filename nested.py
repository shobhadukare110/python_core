age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible.")

    if age >= 21:
        print("You can enter.")
    else:
        print("You cannot enter.")
else:
    print("You are not eligible.")

