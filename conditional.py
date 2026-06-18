# conditional statements
# if...else...
age = 23
if age >= 18:
    print("You are an adult")
else:
        print("you are a child")

marks = 102
if marks >= 80 and marks <=100:
    print("Grade A")
elif marks >= 70 and marks <80:
    print("Grade B")
elif marks >=60 and marks <70:
    print("Grade C")
elif marks >=50 and marks <60:
    print("Grade D")  
else:
    print("Below Average")

    correct_username= "Salim"   
    correct_password= "1234567"

    username=input("Enter username")
    password=input("Enter Password")

    if username == correct_username and password == correct_password:
         print("login successfull")
    else:
         print("invalid credentials")