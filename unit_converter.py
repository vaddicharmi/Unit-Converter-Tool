print("===== UNIT CONVERTER TOOL =====")

while True:
    print("\nSelect Conversion:")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        km = float(input("Enter Kilometers: "))
        miles = km * 0.621371
        print("Miles =", round(miles, 2))

    elif choice == "2":
        miles = float(input("Enter Miles: "))
        km = miles / 0.621371
        print("Kilometers =", round(km, 2))

    elif choice == "3":
        celsius = float(input("Enter Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print("Fahrenheit =", round(fahrenheit, 2))

    elif choice == "4":
        fahrenheit = float(input("Enter Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print("Celsius =", round(celsius, 2))

    elif choice == "5":
        print("Thank you for using Unit Converter Tool!")
        break

    else:
        print("Invalid Choice! Please try again.")
