class RentalItem:
    def __init__(self, name, days) -> None:
        self.days = days
        self.name = name

    def rental_cost(self):
        return self.days * 2


class BikeRental(RentalItem):
    def rental_cost(self):
        return self.days * 5


class KayakRental(RentalItem):
    def rental_cost(self):
        return self.days * 8 + 12


def calculate_costs(items):
    cost_daily = []
    total = 0
    for item in items:
        cost_daily.append(item.rental_cost())
        total += cost_daily[-1]

    return cost_daily, total

a = BikeRental("cba", 1)
b = KayakRental("d", 2)
c = RentalItem("f", 9)

print(calculate_costs([a,b,c]))