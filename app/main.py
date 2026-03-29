def calculate_discount(price, discount):
    if discount > 100:
        return price - (price * discount / 100)

    return price


def process_user_data(data):
    print("Processing...")
