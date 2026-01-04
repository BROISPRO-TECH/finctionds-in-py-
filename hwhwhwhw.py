# Program to calculate circumference and area of a circle
r = int(input("Enter the radius of circle: "))
def circumference(radius):
    return 2 * 3.14 * radius

def area(radius):
    return 3.14 * radius * radius

print("Circumference of circle is:", circumference(r))
print("Area of circle is:", area(r))