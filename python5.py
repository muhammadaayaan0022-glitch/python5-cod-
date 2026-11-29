temperature=int(input("ENTER TODAY'S TEMPERATURE"))
if temperature<20:
    outfit="jacket"
    print("IT IS COLD TODAY")
    print("WEAR A ",outfit)
else:
    outfit="t-shirt"
    print("it is warm today")
    print("wear a ",outfit)

is_raining=input("It is raining or not")
if is_raining == "yes":
    print("bring an umbrella")

wind_speed=int(input("Enter the wind speed in km/h: "))


if wind_speed>30:
    needs_windbreaker ="yes"
    print("it is windy today")
    print("wear a wind-breaker over it ",outfit)

else:
    needs_windbreaker="no"
    print("it is calm today")
    print("no wind-breaker need over it ",outfit)

has_puddles=input("Are there puddles on the ground ? yes/no ")
if has_puddles=="yes":
    shoes="boots"
    print("the ground is wet ")
    print("wear",shoes)

else:
    shoes="sneakers"
    print("the ground is dry")
    print("wear",shoes)

print("")
print("weather check complete")

print("==== weather outfit picker ======")
print("temperature",temperature)
print("outfit",outfit)
print("raining",is_raining)
print("windbreaker needed",needs_windbreaker)
print("shoes choosen",shoes)
print("=====")
