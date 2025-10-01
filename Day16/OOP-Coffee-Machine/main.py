from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_machine = CoffeeMaker()
money_machine = MoneyMachine()

while True:
    user_input = input(f"What would you like? ({menu.get_items()}):")
    if user_input.lower() == 'off':
        break
    elif user_input.lower() == 'report':
        coffee_machine.report()
        money_machine.report()
    else:
        item = menu.find_drink(user_input)

        if coffee_machine.is_resource_sufficient(item) and money_machine.make_payment(item.cost):
            coffee_machine.make_coffee(item)
