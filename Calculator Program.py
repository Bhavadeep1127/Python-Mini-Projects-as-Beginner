def Calculator(num1,num2,operator):
  if operator == "+":
    return num1 + num2
  elif operator == "-":
    return num1 - num2
  elif operator == "*":
    return num1 * num2
  elif operator == "/":
    return num1 / num2
num1 = int(input("Enter the 1st integer: "))
num2 = int(input("Enter the 2nd integer: "))
operator = input("Enter an operator(+,-,*,/): ")
print(Calculator(num1,num2,operator))