orders = [
    {"item":"Paneer Tikka","price":250,"delivered":True},
    {"item":"Masala Dosa","price":120,"delivered":True},
    {"item":"Cold Coffee","price":180,"delivered":True}
]

total_bills = 0
for order in orders:

    if order["delivered"]==True:
        print(f"Delivered:{order['item']},{order["price"]}")

        total_bills += order["price"]


print(f"total_bills = ₹{total_bills}")


