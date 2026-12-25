


import random
import data


def next_day():
    """
    Yek rooz jelo miravad va gheymat-ha ra ba arze va taghaza taghir midahad.
    """
    print("\nRooz-e jadid:")

    for c in range(len(data.company_names)):

       
        d = data.demand[c] + random.randint(100, 1000)
        s = data.supply[c] + random.randint(100, 1000)

        change = (d - s) / (d + s) * 0.05

        old = data.prices[c]
        new_price = round(old * (1 + change))

        if new_price < 1:
            new_price = 1

        data.prices[c] = new_price

        print(data.company_names[c], "| taghaza:", d, "| arze:", s, "| ghabl:", old, "| jadid:", data.prices[c])

        data.demand[c] = 0
        data.supply[c] = 0
