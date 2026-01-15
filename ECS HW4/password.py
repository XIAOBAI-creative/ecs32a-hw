password = input("Enter password:")
special = ["!", "@", "#", "$", "%", "&"]

if len(password) >= 8:
    print("Has length")
for l in password:
    if l.islower():
        print("Has lower case")
        break
for l in password:
    if l.isupper():
        print("Has upper case")
        break
for l in password:
    if l.isdigit():
        print("Has digit")
        break
for l in password:
    if l in special:
        print("Has special")
        break
