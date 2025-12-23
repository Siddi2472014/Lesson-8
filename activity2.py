number=int(input("Enter the numerator: "))
denominator=int(input("Enter the denominator: "))
if number%denominator==0:
    print(f"{number} is divisible by {denominator}")
else:  
    print(f"{number} is not divisible by {denominator}")