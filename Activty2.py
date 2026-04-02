numer=int(input("Enter a number(numerator): "))
denom=int(input("Enter a number(denominator): "))
if numer % denom == 0:
    print(str(numer)+"is divisible by"+str(denom))
else:
    print(str(numer)+"is not divisible by"+str(denom))