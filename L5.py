temperature = int(input("Enter today's temperature in celsius :"))
if temperature < 20:
    outfit = "jacket"
    print("it is cold today")
    print("wear a ",outfit)
else:
     outfit = "T-shirt"
     print("it is warm today")
     print("wear a ",outfit)
is_raining = input("Is it raining today?(yes/no):")
if is_raining == "yes":
    print("Bring a umbrella")
wind_speed = int(input("Enter wind speed"))
if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It is windy today")
    print("Wear a windbreaker",outfit)
else:
     needs_windbreaker = "no"
     print("It is not windy today")
     print("Don't wear a windbreaker",outfit)
has_puddles = input("puddles?(yes/no)")
if has_puddles == "yes":
    shoes = "boots"
    print("The ground is wet")
    print("wear",shoes)
else:
    shoes = "sneakers"
    print("The ground is dry")
    print("wear",shoes)
print("===== WEATHER OUTFIT PICKER =====")
print("Temperature:", temperature)
print("Outfit Chosen:", outfit)
print("Raining:", is_raining)
print("Windbreaker Needed:", needs_windbreaker)
print("Shoes Chosen:", shoes)
print("===================================")




