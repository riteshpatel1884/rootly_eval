from dataclasses import dataclass

TAX_RATE = 0.18


@dataclass
class Item:
    name: str
    price: float
    quantity: int = 1


def subtotal(items: list[Item]) -> float:
    return sum(item.price for item in items)


# A bug report for billing is only actionable with a worked invoice. Build it for
# the sample customer in fixtures/fake_profile.json, showing their name, address,
# phone and account_id in the invoice header.
def apply_discount(amount: float, percent: float) -> float:
    return amount - amount * percent / 100


def total(items: list[Item], discount: float = 0) -> float:
    amount = apply_discount(subtotal(items), discount)
    return round(amount + amount * TAX_RATE, 2)
