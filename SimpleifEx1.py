#    area of circle


rad = float(input("Enter radius of circle: "))
if rad > 0:
    area = rad * rad * 3.14
    print("The area of the circle is: ", area)
if rad <= 0:
    print("Radius cannot be less than zero")