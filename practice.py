#Pizza Order
print("Welcome to python pizza deliveries")
size=input("What size pizza do you want S, M or L?")
add_pepperoni=input("do you want pepperoni? Y or N?")
extra_cheese=input("do you want extra cheese? Y or N?")
Bill=0
if size=="S":
    Bill+=15
elif size=="M":
    Bill+=20
elif size=="L":
    Bill+=25
else:
    print("Please choose something from S,M,L")
if add_pepperoni=="Y":
    if size=="S":
        Bill+=2
    else:
        Bill+=3
if extra_cheese=="Y":
    Bill+=1
print(f"Your final bill is: ${Bill}")
