def add(a, b):
   return a + b

def sub(a, b):
   return a - b

def mul(a, b):
   return a * b

def div(a, b):
   return a / b

while True:
    try:
        print("\n----Calculator Menu----")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Quit")

        choice = input("Choose option(1-5): ")

        if choice == "5":
            print("Quitting program... Goodbye!")
            break


        if choice in ["1", "2", "3", "4"]:
            first = int(input("First Number: "))
            second = int(input("Second number: "))

        if choice == "1":
            print(f"Result: {add(first, second)}")
        elif choice == "2":
            print(f"Result: {sub(first, second)}")
        elif choice == "3":
            print(f"Result: {mul(first, second)}")
        elif choice == "4":
            print(f"Result: {div(first, second)}")
        else:
            print("Invalid option! Choose option(1-5)")
            

    except ZeroDivisionError:
        print("Cannot divide by zero!")  

    except ValueError:
        print("Error: Please enter a valid number!")          

