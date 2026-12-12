import math

class cse:
    def mech(self, radius):
        area = math.pi * (radius ** 2)
        print("The area of the circle is:", area)

r = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(r)
