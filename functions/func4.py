import math

def circle(radius):
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius

    return area, circumference

r = float(input("Enter radius: "))

area, circumference = circle(r)

print("Area:", round(area, 2))
print("Circumference:", round(circumference, 2))