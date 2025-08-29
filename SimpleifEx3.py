#   area of square

side = float(input("Enter the side of the square: "))
if side > 0:
    area = side**2
    print("The area of the square is: ", area)
if side <= 0:
    print("Enter Positive Value ")