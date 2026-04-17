PRICES = {
    "apple": 1.0,
    "banana": 0.5,
    "cherry": 0.75,
    "mango": 1.0,
    "pineapple": 1.5,
    "dragonfruit": 2.0,
    "durian": 2.75,
}

DISCOUNT_THRESHOLD = 10
DISCOUNT_RATE = 0.9


def calculate_total_price(items):
    total = 0

    for item in items:
        price = PRICES.get(item)
        if price is None:
            print("Unknown item: " + item)
            continue
        total += price

    if total >= DISCOUNT_THRESHOLD:
        total *= DISCOUNT_RATE

    return total


if __name__ == "__main__":
    print("run `pytest tests/smells1_test.py` instead.")