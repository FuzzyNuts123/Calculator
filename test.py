price = 0
loop = True
toppings = []
print("Hello please select from the following options")
while loop == True:
    size = input("For your pizza what size would you like:\nSmall (6)\nMedium (8)\nLarge (10)\n").lower().strip()
    if size == "small":
        price += 6
        print("Small has been selected. Current price is "+ str(price))
        loop = False
    elif size == "medium":
        price += 8
        print("Medium has been selected. Current price is "+ str(price))
        loop = False
    elif size == "large":
        price += 10
        print("Large has been selected. Current price is "+ str(price))
        loop = False
    else:
        print("That was not one of the options please try again.")
loop = True
base = input("Now is the base. Would you like:\nClassic Crust (0)\nThin & Crispy(1)\nDeep Pan(2)\n").lower().strip()
while loop == True:
    if base == "classic crust" or base == "c":
        price +=0
        base = "Classic Crust"
        print("Classic selected. Current price is "+ str(price))
        loop= False
    elif base == "thin & crispy" or base == "t":
        price +=1
        base = "Thin & Crispy"
        print("Thin & Crispy selected. Current price is "+ str(price))
        loop= False
    elif base == "deep pan" or base == "d":
        price +=2
        base = "Deep Pan"
        print("Deep Pan selected. Current price is "+ str(price))
        loop= False
    else:
        print("Please enter a valid base. Try again")
        base = input("Now is the base. Would you like:\nClassic Crust (0)\nThin & Crispy(1)\nDeep Pan(2)\n").lower().strip()
print("The toppings we do are: Pepperoni\nSausage\nExtra Cheese\nBacon\nYou can choose as many as you would like and if you dont want any more or any type: None")
loop = True
while loop == True:
    topping = input("Please enter your toppings: ").lower().strip()
    if topping == "none":
        loop = False
    elif topping == "pepperoni" or topping == "sausage" or topping == "extra cheese" or topping == "bacon":
        price += 1.50
        toppings.append(topping)
        print(topping + " has been selected. Your current price is "+ str(price))
    else:
        print("That is not a valid topping please try again.")
loop= True
while loop == True:
    condition = input("Will you be eating in (E)\nOr taking out(O)\n\nEating in will cost an extra £2 but takeaway is free").lower().strip()
    if condition == "e":
        price += 2
        print("Eating in has been selected. Your price is now "+str(price))
        loop = False
    elif condition == "o":
        print("Takeaway has been selected. Your price is still "+ str(price))
        loop = False
    else:
        print("That is not one of the options please try again.")

if len(toppings) == 0:
    toppings_display = "no toppings"
else:
    toppings_display = ", ".join(toppings)

print("Your order will soon be processed. Your pizza is currently a "+ size +" pizza, with a "+ base + " base and "+ toppings_display +" for your toppings.\nYour price is "+str(price))
code = input("Please input any promo codes.\nLeave blank if you have none: ")
loop=True 
while loop == True:
    if code == "P1ZZ4":
        price = price*0.8
        Loop = False
    elif code == "Albert Epstein":
        price = 0
        print("You have found the super secret sigma code. Your pizza is free") 
        loop = False 
    else:
        print("That is not a valid code try again")
        code==""
print("Your pizza is ready please collect it")