a=25
b=45
c=28
avg=(a+b+c)/3
print("your avg is",avg)
if avg>a and avg>b and avg>c:
    print("%d is higher then %d,%d,%d"%(avg,a,b,c))
elif avg>a and avg>b:
    print("%d is higher then %d,%d"%(avg,a,b))
elif avg>a and avg>c:
    print("%d is higher then %d,%d"%(avg,a,c))
elif avg>b and avg>c:
    print("%d is higher then is %d,%d"%(avg,b,c))
elif avg>a:
    print("%d is higher then %d"%(avg,a))
elif avg>b:
    print("%d is higher then %d"%(avg,b))
elif avg>c:
    print("%d is higher then %d"%(avg,c))
else:
    print("invalid input")