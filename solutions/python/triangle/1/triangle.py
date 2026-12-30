def equilateral(sides):
    a,b,c = sorted(sides)
    if a == b and b == c and a != 0 and b != 0 and c != 0:
        return True

    else:
        return False
        
    pass


def isosceles(sides):
    a,b,c = sorted(sides)
    return a>0 and (a +b >= c) and (a == b or b == c)

def scalene(sides):
    a,b,c = sorted(sides)
    return a >0 and (a+b>=c) and (a!=b and b!=c and a!=c)
    pass
