#   area of triangle


b,h=(float(input("Enter the base of the triangle: ")),
     float(input("Enter the height of the triangle: ")))

if b > 0 and h > 0:
    area = b * h
    print("The area of the triangle is: ", area)
if b <= 0 or h <=0:
    print("Enter Positive Value ")