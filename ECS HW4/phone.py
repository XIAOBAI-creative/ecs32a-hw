phone = input("Enter number as ### ###-####:")        
valid = len(phone) == 12
pos = 0
while valid and pos < 12:
    if pos == 3:
        valid = phone[pos] == " "
    elif pos == 7:
        valid = phone[pos] == "-"
    else:
        valid = phone[pos].isdigit()
    pos = pos + 1
if valid:
    print("Valid")
else:
    print("Invalid")
