days = int(input("How many days are you staying at the hotel: "))

hotel = days * 3000
print("Hotel cost = ", hotel)

people = int(input("how many people are traveling "))

print("1. train = 800")
print("2. bus = 500")
print("3. plane = 4000")

choice = int(input("Choose transportation: "))

if choice == 1:
   travel_cost = people * 800
elif choice == 2:
   travel_cost =  people * 500
elif choice == 3:
   travel_cost = people * 4000
else:
    print("invalid,setting travel cost to 0")


total = hotel + travel_cost
print("the final cost = ", total)















































