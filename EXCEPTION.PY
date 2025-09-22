c=90
try:
    x=int(input("enter a value"))
    print(x)
except NameError:
    print("variable not declared")
except:
    print("something went wrong")
finally:
    print("nothing")

try:
    x=int(input("enter a value"))
    print(x)
except NameError:
    print("variable not declared")
finally:
    print("nothing")