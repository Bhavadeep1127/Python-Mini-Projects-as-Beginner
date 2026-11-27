def Palindrome_Checker(Value):
  value1 = value[::-1]
  if value == value1:
    print("It is an palindrome 🎉🎉")
  else:
    print("Not an palindrome")
value = input("Enter a value: ")
Palindrome_Checker(value)