x = int(input("enter a number"))
if x > 10:
    if x % 5 == 0:
        print("x > 10 and divisible by 5")
    else:
        print("x > 10 but not divisible by 5")
else:
    print("number is less than 10")