a = float(input("Enetr number:"))
operator = input("operator:")
b = float(input("Enetr a number:"))

if operator == "+":     
    print("sum is :",a+b)

elif operator =="-":
    print("subtracction is:",a-b)

elif operator =="*":
    print("multiplaction is:",a*b)  

elif operator =="/":
    print("division is:",a/b)

elif operator =="%":
    print("modulus is:",a%b)  

elif operator =="**":
    print("exponentiation is",a**b)

elif operator =="//":
    print("floor dividion is:",a//b)        

else:
    print("Envalid operator")          


   