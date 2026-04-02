cycle1=int(input("Enter a cyclist speed: "))
cycle2=int(input("Enter the 2 cyclist speed: "))
cycle3=int(input("Enter the 3 cyclist speed: "))
avg=(cycle1+cycle2+cycle3)/3
print("The average speed of the cyclists is:",avg)

if avg > cycle1 and avg > cycle2 and avg > cycle3:
    print("%d is higher than %d,%d,%d" %(avg, cycle1, cycle2, cycle3))
    print("Average speed is higher than all the cyclists.")
elif avg > cycle1 and avg > cycle2:
    print("%d is higher than %d,%d" %(avg, cycle1, cycle2))
    print("Average speed is higher than cycle 1 and cycle 2.")
elif avg > cycle1 and avg > cycle3:
    print("%d is higher than %d,%d" %(avg, cycle1, cycle3))
    print("Average speed is higher than cycle 1 and cycle 3.")
elif avg > cycle3 and avg > cycle2:
    print("%d is higher than %d,%d" %(avg, cycle3, cycle2))
    print("Average speed is higher than cycle 3 and cycle 2.")
elif avg > cycle1:
    print("%d is higher than %d" %(avg, cycle1))
    print("Average speed is higher than cycle 1.")
elif avg > cycle2:
    print("%d is higher than %d" %(avg, cycle2))
    print("Average speed is higher than cycle 2.")
elif avg > cycle3:
    print("%d is higher than %d" %(avg, cycle3))
    print("Average speed is higher than cycle 3.")
else:
    print("INVALID INPUT")