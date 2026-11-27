def Email_Validator(First_name,Last_name,Rest):
    if "@" in Rest:
      print("Valid Email")
    else:
      print("Invalid Email")
First_name = input("Please enter your First name: ")
Last_name = input("Please enter your Last name: ")
Rest = input("Please enter rest of the part in Email: ")
Email_Validator(First_name,Last_name,Rest)