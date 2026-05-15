import menu
from menu import MenuItem
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee = Menu()
report = CoffeeMaker()
customer_choice = input(f"What would your like? {(coffee.get_items())}: ")

if customer_choice.lower() == "off":
    print("Machine Shutting down")

elif customer_choice.lower() == "report":
    print(report.report())
else:






