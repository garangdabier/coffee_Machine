from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

my_money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
menu = Menu()

is_on = True

my_money_machine.report()
coffee_maker.report()

while is_on:
    options = menu.get_items()
    choice = input("What would you like? ")