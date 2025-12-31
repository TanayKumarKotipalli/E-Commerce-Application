import csv
products = {}
orders = {}
import csv
def export_order_to_csv():
    with open("orders.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Customer Name", "Product", "Quantity", "Total"])

        for cname, orders_list in orders.items():
            for order in orders_list:
                writer.writerow([
                    cname,
                    order["products"],
                    order["qty"],
                    order["total"]
                ])

    print("Orders exported successfully to orders.csv")
def add_products():
    pid = int(input("Enter the product id:"))
    if pid in products:
        print("Product already exists!")
    else:
        name = input("Enter the product name:")
        price = float(input("Enter the price of product:"))
        stock = int(input("Enter the stock quantity:"))
        products[pid] = {"name": name, "price": price, "stock": stock}
        print(products)

def view_products():
    if not products:
        print("No products found!")
    else:
        print("Available products:")
        for pid, details in products.items():
            print(f"ID:{pid}, Name:{details['name']}, Price:{details['price']}, Stock:{details['stock']}")
def place_order():
    pid = int(input("Enter the product id to buy:"))
    if pid in products:
        quantity = int(input("Enter the quantity of product you want:"))
        if 0 < quantity <= products[pid]["stock"]:
            cname = input("Enter your name please:")
            total = quantity * products[pid]["price"]
            products[pid]["stock"] -= quantity

            if cname not in orders:
                orders[cname] = []

            orders[cname].append({
                "products": products[pid]["name"],
                "qty": quantity,
                "total": total
            })

            print(f"Order placed! Total: {total}")
        else:
            print("Insufficient stock or invalid input!")
    else:
        print("Product not found!")
def view_orders():
    if not orders:
        print("No orders placed!")
    else:
        for cname, orders_list in orders.items():
            print(f"\nOrders of {cname}:")
            for order in orders_list:
                print(f"- {order['products']} x {order['qty']} = {order['total']}")
def menu():
    while True:
        print("\nE - Commerce Application")
        print("1. Add products")
        print("2. View products")
        print("3. Place Order")
        print("4. view Orders")
        print("5.Export orders to CSV")
        choice = int(input("Choose among options (1 or 2 or 3 or 4 or 5):"))
        if choice == 1:
            add_products()
        elif choice == 2:
            view_products()
        elif choice == 3:
            place_order()
        elif choice == 4:
            view_orders()
        elif choice == 5:
            export_order_to_csv()
menu()
