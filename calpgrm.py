#calculator program

#input = num 1, num 2
#operators = "+,-,*,/"
#output = operation of 2 numbers

num1 = int(input("give num1: "))
num2 = int(input("give num2: "))
operator = input("give operator: ")

if operator == "+":
    print(f"Addition of 2 numbers{num1+num2}")

elif operator == "-":
    print(f"Substraction of 2 numbers {num1-num2}")    

elif operator == "*":
    print(f"Multiplication of 2 numbers{num1*num2}")    

elif operator == "/":
    print(f"Division of 2 numbers{num1/num2}")    

else:
    print("It is invalid!!")