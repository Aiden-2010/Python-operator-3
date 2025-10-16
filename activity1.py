num1 = 5
if(type(num1) is int):
    print("True")
else:
    print("False")
num2 = 5.0
if (type(num2) is not float):
    print("True")
else:
    print("False")
num3 = 20
num4 = 20
if(num3 is num4):
    print("num 3 and num4 are the same")
num4 = 30
if(num3 is not num4):
    print("num3 and num4 are not the same")