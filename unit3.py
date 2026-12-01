age=int(input("Enter your age: "))

##Driving Eligiblity##
if age>=18:
    print("Allow to drive")
else:
    print("Not allowed to drive")

##Employment Eligibility##
if age>=18 and age<=60:
    print("Eligible for employment")
else:
    print("Not eligible for employment")