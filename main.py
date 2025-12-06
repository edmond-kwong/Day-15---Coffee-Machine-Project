MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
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
    "money": 0.0
}

repeat = True
enough_ingredients = True
expected_input = ["off", "report", "espresso", "latte", "cappuccino"]
check_ingredients = ["water", "milk", "coffee"]

while repeat:
    # TODO: 1. Prompt user "What would you like? (espresso/latte/cappuccino): ".
    user_cmd = input("What would you like? (espresso/latte/cappuccino): ").lower()
    while user_cmd not in expected_input:
        drink = input("Invalid input. What would you like? (espresso/latte/cappuccino): ").lower()

    # TODO: 2. Turn off Coffee Machine by entering "off" to the prompt.
    if user_cmd == "off":
        repeat = False

    # TODO: 3. Print report of all coffee machine resources.
    elif user_cmd == "report":
        print(f"Water: {resources["water"]}ml")
        print(f"Milk: {resources["milk"]}ml")
        print(f"Coffee: {resources["coffee"]}g")
        print(f"Money: ${resources["money"]}")

    # TODO: 4. Check resources sufficient to make drink order.
    else:
        for items in check_ingredients:
            if MENU[user_cmd]["ingredients"][items] > resources[items]:
                print(f"Sorry there is not enough {items}.")
                enough_ingredients = False
                break

        # TODO: 5. Process coins.
        if enough_ingredients:
            print("Please insert coins.")
            num_quarters = int(input("How many quarters?: "))
            num_dimes = int(input("How many dimes?: "))
            num_nickles = int(input("How many nickles?: "))
            num_pennies = int(input("How many pennies?: "))

            # TODO: 6. Check transaction successful.
            sum_collected = num_quarters * 0.25 + num_dimes * 0.1 + num_nickles * 0.05 + num_pennies * 0.01
            if sum_collected < MENU[user_cmd]["cost"]:
                print("Sorry that's not enough money. Money refunded.")
            else:
                if sum_collected > MENU[user_cmd]["cost"]:
                    resources["money"] += MENU[user_cmd]["cost"]
                    print(f"Here is ${round(sum_collected - MENU[user_cmd]["cost"], 2)} in change.")

                # TODO: 7. Make coffee.
                for items in check_ingredients:
                    resources[items] -= MENU[user_cmd]["ingredients"][items]
                print(f"Here is your {user_cmd} ☕️. Enjoy!")
