import data
from companies import choose_company
from investors import choose_investor
from tools import read_number


def buy():
    """
    Kharid-e saham baraye yek sarmayegozar.
    """
    i = choose_investor()
    c = choose_company()
    count = read_number("Chand ta mikhari: ", 1, 1000000)
    cost = count * data.prices[c]

    if count > data.shares_left[c]:
        print("Saham-e kafi nist")
    elif cost > data.cash[i]:
        print("Pool-e kafi nist")
    else:
        data.cash[i] -= cost
        data.shares_left[c] -= count
        data.portfolio[i][c] += count
        data.demand[c] += count
        print("Kharid anjam shod. Hazine:","cost")


def sell():
    """
    Foroosh-e saham-e yek sarmayegozar.
    """
    i = choose_investor()
    c = choose_company()
    count = read_number("Chand ta miforooshi: ", 1, 1000000)

    if count > data.portfolio[i][c]:
        print("In tedad saham nadari")
    else:
        income = count * data.prices[c]
        data.cash[i] += income
        data.shares_left[c] += count
        data.portfolio[i][c] -= count
        data.supply[c] += count
        print("Foroosh anjam shod. Daramad:","income")


def show_portfolio():
    """
    Sabad-e saham va arzesh-e kol ra neshan midahad.
    """
    i = choose_investor()
    total = data.cash[i]
    print("\nSabad-e saham-e", data.investor_names[i])
    for c in range(len(data.company_names)):
        count = data.portfolio[i][c]
        if count > 0:
            value = count * data.prices[c]
            total += value
            print(data.company_names[c], ":", count, "saham =", value)
    print("Pool:", data.cash[i])
    print("Arzesh-e kol:", total)
