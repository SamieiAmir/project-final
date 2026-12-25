import data
from tools import read_number


def show_companies():
    """
    List-e sherkat-ha ra neshan midahad.
    """
    print("\nSherkat-ha:")
    for i in range(len(data.company_names)):
        print(i + 1, data.company_names[i], "| gheymat:", data.prices[i], "| mojood:", data.shares_left[i])


def add_company():
    """
    Yek sherkat-e jadid ezafe mikonad.
    """
    name = input("Esm-e sherkat: ").strip()
    if name == "" or name in data.company_names:
        print("Esm khali ya tekrari ast")
        return
    price = read_number("Gheymat: ", 1, 1000000)
    count = read_number("Tedad-e saham: ", 1, 1000000)
    data.company_names.append(name)
    data.prices.append(price)
    data.shares_left.append(count)
    data.demand.append(0)
    data.supply.append(0)
    for row in data.portfolio:
        row.append(0)
    print("Sherkat ezafe shod")


def choose_company():
    """
    Karbar yek sherkat ra entekhab mikonad.

    Returns:
        index-e sherkat dar list
    """
    show_companies()
    return read_number("Shomare-ye sherkat: ", 1, len(data.company_names)) - 1
