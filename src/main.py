from utils import square, is_even, celsius_to_fahrenheit

def main():
    try:
        user_input = float(input("Enter a number: "))

        num_square = square(user_input)
        even_status = "even" if is_even(user_input) else "odd"
        fahrenheit = celsius_to_fahrenheit(user_input)

        print(f"Square of {user_input}: {num_square}")
        print(f"The number {user_input} is {even_status}.")
        print(f"{user_input}°C is equivalent to {fahrenheit}°F.")
    except ValueError:
        print("Please enter a valid numeric value.")

if __name__ == "__main__":
    main()

    from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name = input("Enter your name: ")
    print(greet(name))

    try:
        user_input = float(input("Enter a number: "))
        num_square = square(user_input)
        even_status = "even" if is_even(user_input) else "odd"
        fahrenheit = celsius_to_fahrenheit(user_input)

        print(f"Square of {user_input}: {num_square}")
        print(f"The number {user_input} is {even_status}.")
        print(f"{user_input}°C is equivalent to {fahrenheit}°F.")
    except ValueError:
        print("Please enter a valid numeric value.")

if __name__ == "__main__":
    main()