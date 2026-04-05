a = int(input("enter a number: "))
b = int(input("enter a number: "))

choice = input("Choose operation (+, -, *, /): ")

if choice == "+":
    print("a+b: ",a+b)
elif choice == "-":
    print("a-b: ",a - b)
elif choice == "*":
    print("a*b: ",a*b)
elif choice == "/":
    print("a/b: ",a/b)
else:
    print("you haven't select any")  