order = []
total =0
while True:
    name = input("Enter food item name: ")
    price= float(input("Enter the Price of item: "))
    quantity = int(input("Enter the quantity of item: "))
    item = {"name": name, "price": price, "quantity": quantity}
    order.append(item)
    choice = input("Do you want to add more items? (yes/no): ")
    if choice.lower() != "yes":
        break

for item in order:
    total += item["price"] * item["quantity"]

discount = 0
if total > 1000:
    discount = total * 0.10
Delivery_choice = input("Do you want home delivery? (yes/no): ")
delivery_charge = 0
if Delivery_choice == "yes":
    delivery_charge = 50
final_total = total - discount + delivery_charge

def generate_bill(order, total, discount, delivery_charge, final_total):
    print("-----CLI Food Order System Bill -----")
    for item in order:
        print(f"Item: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}")
    print(f"Total: {total}")
    print(f"Discount: {discount}")
    print(f"Delivery Charge: {delivery_charge}")
    print(f"Final Total: {final_total}")
generate_bill(order, total, discount, delivery_charge, final_total)
