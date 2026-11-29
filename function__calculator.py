def add(x,y):
    return x + y
def subtract(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    return x/y
while True:
    print("TYPE YOUR CALCULATIONS HERE")
    print("================================")
    print()
    print("1: addition (+)")
    print("2: subtraction (-)")
    print("3. multiplication (*)")
    print("4. division (/)")
    print("5. exit")
    operation=int(input("What operation do you want to use (1-5)"))
    print("====================================")
    try:
        x=float(input("Type any number"))
        y=float(input("Type any number"))
        if operation==1:
            print(add(x,y))
            print("===================================")
            print()
            continue
        elif operation==2:
            print(subtract(x,y))            
            print("===================================")
            print()
            continue
        elif operation==3:
            print(multiplication(x,y))
            print("===================================")
            print()
            continue
        elif operation==4:
            print(division(x,y))
            print("===================================")
            print()
            continue
        elif operation==5:
            print("GOODBYE!")
            print("=================")
            break
    except ValueError as e:
        print(e)            
        print("===================================")
        print()
        continue
    except ValueError:
        print("Type in numbers not letters")            
        print("===================================")
        print()
        continue
    except ZeroDivisionError:
        print("ERROR ANYTHING DIVIDED BY ZERO = error")            
        print("===================================")
        print()
        continue
    except:
        print("Try again")            
        print("===================================")
        print()
        continue