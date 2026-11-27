temp = float(input("Please enter the temperature: "))
print(f"The temperature you entered is: {temp}")
temp1 = input("Please enter the degree of temperature(F or C): ")
print(f"The degree of themperature you gave is: {temp1}")
if temp1 == "F" or temp1 == "f":
  temp = (temp - 32) * 5/9
  print(f"The temperature after converting into celcius is: {temp}°C")
elif temp1 == "C" or temp1 == "c":
  temp = (temp * 9/5) + 32
  print(f"The temperature after converting into Fahrenheit is: {temp}°F")
else:
  print("Invalid degree!")