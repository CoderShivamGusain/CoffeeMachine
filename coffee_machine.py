Menu = {
    "latte" : {
        "ingredients" : {
            "water" : 200,
            "milk"  : 150,
            "coffee" : 24,
        },
        "cost" : 150
    },
    "espresso" : {
        "ingredients" : {
            "water" : 50,
            "coffee" : 20,
        },
        "cost" : 100,
    },
    "cappuccino" : {
        "ingredients" : {
            "water" : 250,
            "milk"  : 100,
            "coffee" : 25,
        },
        "cost" : 200,
    },
}

Profit = 0

resources = {
    "water" : 500,
    "milk"  : 500,
    "coffee" : 500,
}

def check_resources(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item]>resources[item]:
            print(f"Sorry there is not enough {item}")
            return False
    return True

def process_coins():
    print("Please insert coins: ")
    coins_5  = int(input("How many 5rs coin?: "))
    coins_10 = int(input("How many 10rs coin?: "))
    coins_20 = int(input("How many 20rs coin?: "))
    total = coins_5*5 + coins_10*10 + coins_20*20
    print(f"Total money received: {total}")
    return total

def is_payment_successful(money_recieved, coffee_cost):
    if money_recieved >= coffee_cost:
        global Profit
        Profit += coffee_cost 
        change = money_recieved-coffee_cost
        print(f"Here is your Rs{change} in change. ")
        return True
    else:
        print("Sorry thst's not enough money")
        print(f"Money refunded: {money_recieved}") 
        return False

def  make_coffee(coffee_name, coffee_ingredients):
    for item in coffee_ingredients:
        resources[item] -= coffee_ingredients[item]
    print(f"Here is your {coffee_name}... Enjoy !! \n")

is_on = True

while is_on:
    choice  = input("What would you like to have? (latte/espresso/cappuccino): ")
    if choice =="off":
        is_on = False
    elif choice =="report":
        print(f"Water = {resources['water']}ml")
        print(f"Milk = {resources['milk']}ml")
        print(f"Coffee = {resources['coffee']}ml")
        print(f"Money = Rs{Profit}")
    else:
        coffee_type = Menu[choice]
        print(coffee_type)
        if check_resources(coffee_type['ingredients']):
            payment = process_coins()
            if is_payment_successful(payment,coffee_type['cost']):
                make_coffee(choice, coffee_type['ingredients'])