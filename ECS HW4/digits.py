with_blanks = ""
missing = ["(", ")", "-", " "]
p = input("Enter phone number:")
for c in p:
    if c in missing:
        c = ""
    with_blanks = with_blanks + c
print("Digit string:", with_blanks)
