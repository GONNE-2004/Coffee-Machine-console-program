MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0
}
#Once the user chose a drink then prompt for coin
def coins():
    """Holds the coin conversion"""
    coin_values = {
        "quarter": 0.25,
        "dime": 0.1,
        "nickle": 0.05,
        "penny ": 0.01
    }
    print("Please insert coins:")
    quarters = int(input("How many quarters? "))
    dimes = int(input("How many dimes? "))
    nickles = int(input("How many nickle? "))
    pennies = int(input("How many pennies? "))

    total = (quarters * coin_values["quarter"] + dimes * coin_values["dime"] +
             nickles *  coin_values["nickle"] + pennies * coin_values["penny "])
    return total


is_on = True
while is_on:
# print report of available resource then prompt the same qn to the uer again to choose a drink
    want = input("What would you like? (espresso/latte/cappuccino): ").lower().strip()
    if want in ["espresso","latte","cappuccino","report"]:
        if want == "off":
            is_on = False
        elif want == "report":
            for item in resources:
                print(f"{item}: {resources[item]}")
        else:
            drink = MENU[want]
            cost = drink["cost"]
            print(f"Please insert: ${cost:.2f}")
            money_inserted = coins() #call the function that does coin calculation

            #checking if the amount is than the actual price
            if money_inserted < 0:
                print("Sorry that's not enough money, Money Refunded!")
            else:
                #process the transaction
                resources["money"] += cost
                change = money_inserted - cost
                if change >= 0:
                    print(f"Changed owed is: ${change:.2f}")

                #deduc resource
                for ingredient in drink["ingredients"]:
                    resources[ingredient] -= drink["ingredients"][ingredient]
                    # above code,the right side access the values which are integer for the contents in resource dictionary whereas
                    # the left part, the drink acts as the name of dic whether is latte ect, the string [ingredients] are the keys and
                    # the variable ingredient are the values of the keys which are integers
                print(f"Here is your {want}. Enjoy!")

    else:
        print("Invalid input, please try agin")

