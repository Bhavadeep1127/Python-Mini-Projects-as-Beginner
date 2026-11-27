question1 = "Who is the prime minister of india?"
Option_A = "Modi"
Option_B = "Hrithik Roshan"
Option_C = "Amith Malhotra"
Option_D = "Revanth Reddy"
options = [Option_A, Option_B, Option_C, Option_D]
print(question1)
print(options)
print("Caution: We Request you To Enter The Names In Specified Format")
ans = input("Enter your answer: ")
while ans == Option_A:
    print(f"You enterd the correct answer {Option_A}")
    print("Congrats You Won 🎉🎉🎉")
    break
while ans != Option_A:
    print("You entered the wrong answer! please try again")
    ans = input("Enter your answer: ")
    if ans == Option_A:
        print(f"You enterd the correct answer {Option_A}")
        print("Congrats You Won 🎉")