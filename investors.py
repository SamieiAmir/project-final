import data
from tools import read_number


def show_investors():
    """
    List-e sarmayegozar-ha ra neshan midahad.
    """
    for i in range(len(data.investor_names)):
        print(i + 1, ".", data.investor_names[i], "pool:", data.cash[i])


def add_investor():
    """
    Yek sarmayegozar-e jadid ezafe mikonad.
    """
    name = input("Esm-e sarmayegozar: ").strip()
    if name == "":
        print("Esm khali ast")
        return
    money = read_number("Pool: ", 0, 1000000000)
    data.investor_names.append(name)
    data.cash.append(money)
    data.portfolio.append([0] * len(data.company_names))
    print("Sarmayegozar ezafe shod")


def choose_investor():
    """
    Karbar yek sarmayegozar ra entekhab mikonad.

    Returns:
        index-e sarmayegozar dar list
    """
    show_investors()
    return read_number("Shomare-ye sarmayegozar: ", 1, len(data.investor_names)) - 1
