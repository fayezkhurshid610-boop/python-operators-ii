
height=float(input("enter your height"))
weight=float(input("enter your weight"))
bmi=weight / (height/100)**2
print("your bmi is",bmi)
if bmi<=18.4:
    print("you are underweight")
elif bmi<=24.9:
    print("you are healthy")
elif bmi<=29.9:
    print(" you are fat")
    print("you are very fat")

