import logging 
# logging.basicConfig(level=logging.ERROR)
# logging.basicConfig(level=logging.WARNING)
logging.basicConfig(level=logging.CRITICAL)

def calculate_bill(price,quantity):
    logging.debug("Price = %s",price)
    logging.debug("Quantity = %s",quantity)
    total = price * quantity
    discount = total * 0.10
    final_amount = total - discount
    return final_amount

amount = calculate_bill(1000,3)

print(amount)