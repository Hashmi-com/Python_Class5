temp = int(input("What is a temp?: "))
if temp<55:
    outfit = "jacket"
    print(f"It is cold outside and you should wear a {outfit}")
else:
    outfit = "T-shirt"
    print(f"It is hot outside and you should wear a {outfit}")

isRaining = input("Is it rainning?: ")

if isRaining == "Yes":
    print("It is rainning outside and you should have an umbrella")

windSpeed = int(input("What is a wind speed?: "))
if windSpeed >= 30:
    print("It's windy today wear a wind-breaker")
else:
    print("Do not wear a wind-breaker")