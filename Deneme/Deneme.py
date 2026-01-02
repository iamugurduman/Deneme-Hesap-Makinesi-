import math

print("Welcome To The Calculator..")

while True:  
    print("\nPlease choose your operation.")
    print("1-Sum\n2-Subtraction\n3-Multiplication\n4-Division\n5-Exponentiation\n6-Quit")

    
    selection = input("Please enter a value: ")

    if selection == '6':
        print("Exiting...")
        break  

    
    if selection not in ['1', '2', '3', '4', '5']:
        print("Invalid selection! Please try again.")
        continue  

    try:
        # Sayıları burada tek bir sefer istiyoruz
        a = float(input("Please enter the first number: "))
        b = float(input("Please enter the second number: "))
    except ValueError:
        print("Error: Please enter valid numbers!")
        continue

    # İşlemler
    if selection == '1':
        print(f"Result: {a + b}")
        continue
    elif selection == '2':
        print(f"Result: {a - b}")
        continue
    elif selection == '3':
        print(f"Result: {a * b}")
        continue
    elif selection == '4':
        if b == 0:
            print("Error: Cannot divide by zero!")
            continue
        else:
            print(f"Result: {a / b}")
            continue
    elif selection == '5':
        print(f"Result: {a ** b}")
        continue

