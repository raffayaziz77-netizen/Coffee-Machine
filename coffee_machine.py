MENU = {
    "espresso": {"ingredients": {"water": 50,"milk": 0,"coffee": 18,},"cost": 1.5,},
    "latte": {"ingredients": {"water": 200,"milk": 150,"coffee": 24,},"cost": 2.5,},
    "cappuccino": {"ingredients": {"water": 250,"milk": 100,"coffee": 24,},"cost": 3.0,}
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def resource_checker(menu):
    ingredient = menu[command]['ingredients']
    water_of_order = ingredient['water']
    milk_of_order = ingredient['milk']
    coffee_of_order = ingredient['coffee']
    water_avl = resources["water"]
    milk_avl = resources['milk']
    coffee_avl = resources['coffee']
    if water_of_order>water_avl:
        print("Sorry there is not enough water.")
        return False
    elif milk_of_order>milk_avl:
        print("Sorry there is not enough milk.")
        return False
    elif coffee_of_order>coffee_avl:
        print("Sorry there is not enough coffee.")
        return False
    else:
        return True
def money_calc():
    if is_enough_resources:
        print("Insert coins.")
        quarters = float(input("How many quarters? "))*0.25
        dimes = float(input("How many dimes? "))*0.10
        nickles = float(input("How many nickles? "))*0.05
        pennies = float(input("How many pennies? "))*0.01

        return round(quarters + dimes + nickles + pennies,2)
def money_comparer(money_received,cost):
    global profit
    if money_received >= cost:
        change = round( money_received - cost,2 )
        print(f"Here is ${change} in change.")
        profit += cost
        return True
    else:
        print("Sorry not enough money. Money refunded!")
        return False


profit = 0
is_machine_on = True
while is_machine_on:
    command = input( " What would you like? (espresso/latte/cappuccino): ").lower()
    if command == "off":
        is_machine_on = False
    elif command == "report":
        water_qty = resources["water"]
        milk_qty = resources['milk']
        coffee_qty = resources['coffee']
        print(f"Water: {water_qty}ml\nMilk: {milk_qty}ml\nCoffee: {coffee_qty}g\nMoney: ${profit}")
    else:
        is_enough_resources=resource_checker(MENU)
        payment = money_calc()
        is_enough_money = money_comparer(payment,MENU[command]["cost"])
        if is_enough_resources and is_enough_money:
            ingredients = MENU[command]['ingredients']
            resources["water"] -= ingredients["water"]
            resources["milk"] -= ingredients["milk"]
            resources["coffee"] -= ingredients["coffee"]




