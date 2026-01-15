ira = float(input("Enter an initial Roth IRA deposit amount:"))
y = 0
p = int(input("Enter an annual percent rate of return:"))
ir = ira
while ir <= ira *2:
    ir += ir * p / 100
    y += 1
    format_ir="${:0.2f}".format(ir)
    print("Value after year ",y,": ",format_ir,sep="")
    

print("It will take ",y," years to double your investment with a ",p,"% APR.", sep="")
    
