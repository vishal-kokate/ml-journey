def get_total_bill(orders):

    total_bill = 0

    for order in orders:
        if order['delivered']==True:
            total_bill += order["price"]

    return total_bill        

lunch_orders = [
        {'item':'Paneer Tikkka' , 'price':150,'delivered':True},
        {'item':'Jeera Rice','price':90,'delivered':False},
        {'item':'Roties','price':200,'delivered':True}
    ]

dinner_orders = [
        {'item':'Chicken_Handi','price':1000,'delivered':True},
        {'item':'Butter Naan','price':350,'delivered':True},
        {'item':'Rice','price':120,'delivered':True}
    ]

lunch_bill = get_total_bill(lunch_orders)
dinner_bill = get_total_bill(dinner_orders)


print(f"Lunch Bill: ₹{lunch_bill}")
print(f"Dinner Bill: ₹{dinner_bill}")