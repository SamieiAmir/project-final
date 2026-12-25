from companies import show_companies, add_company
from investors import show_investors, add_investor
from portfolio import buy, sell, show_portfolio
from market import next_day


def show_menu():
    """
    Menu-ye asli ra chap mikonad.
    """
    print("""
===== Bazar-e Bourse =====
1. Sherkat-ha          2. Sherkat-e jadid
3. Sarmayegozar-ha     4. Sarmayegozar-e jadid
5. Kharid              6. Foroosh
7. Sabad-e saham       8. Rooz-e bad
0. Khorooj""")


while True:
    show_menu()
    choice = input("Entekhab: ")

    match choice:
        case "1":
            show_companies()
        case "2":
            add_company()
        case "3":
            show_investors()
        case "4":
            add_investor()
        case "5":
            buy()
        case "6":
            sell()
        case "7":
            show_portfolio()
        case "8":
            next_day()
        case "0":
            print("Khodahafez")
            break
        case _:
            print("Entekhab-e eshtebah")
