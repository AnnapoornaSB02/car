import sys
if len(sys.argv)==5:
    car_brand=sys.argv[1]
    car_model=sys.argv[2]
    car_year=sys.argv[3]
    car_color=sys.argv[4]
    print("User input Values")
else:
    print("Default values")
    car_brand="BMW"
    car_model="2025 model"
    car_year="2025"
    car_color="RED"
print("Vehicle profile")
print("car brand is:",car_brand)
print("car model is :",car_model)
print("car year is :",car_year)
print("car color is:",car_color)
