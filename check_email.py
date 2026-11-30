email = (input("Enter your email: "))
if "@" in email and "." in email :
    print(email)
else:
    print("invalid email")

index_1 = email.index("@")
index_2 = email.index(".")
if index_1 < index_2:
    print("vaild email")

else:
    print("invalid email") 