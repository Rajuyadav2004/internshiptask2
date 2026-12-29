
# Three Conversion Functions

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def kilometers_to_miles(km):
    return km * 0.621371


def kilograms_to_pounds(kg):
    return kg * 2.20462


# Main Menu

while True:
    print("\n===== CONVERSION MENU =====")
    print("1. Celsius to Fahrenheit")
    print("2. Kilometers to Miles")
    print("3. Kilograms to Pounds")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            value = float(input("Enter temperature in Celsius: "))
            result = celsius_to_fahrenheit(value)
            print("Temperature in Fahrenheit:", round(result, 2))

        elif choice == 2:
            value = float(input("Enter distance in Kilometers: "))
            result = kilometers_to_miles(value)
            print("Distance in Miles:", round(result, 2))

        elif choice == 3:
            value = float(input("Enter weight in Kilograms: "))
            result = kilograms_to_pounds(value)
            print("Weight in Pounds:", round(result, 2))

        elif choice == 4:
            print("Thank you! Program ended.")
            break

        else:
            print("Invalid choice! Please enter 1 to 4.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

