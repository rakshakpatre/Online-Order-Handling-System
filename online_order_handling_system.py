orders = [] 

# --------------------------
# FUNCTION: CREATE ORDER
# --------------------------
def create_order():
    print("\n=== Create New Order ===")
    customer_name = input("Enter customer name: ")
    product_name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price per item: "))

    order = {
        "customer_name": customer_name,
        "product_name": product_name,
        "quantity": quantity,
        "price": price,
        "total": quantity * price
    }

    orders.append(order)
    print("\n Order created successfully!")


# --------------------------
# FUNCTION: READ ALL ORDERS
# --------------------------
def view_orders():
    print("\n=== All Orders ===")
    if not orders:
        print("No orders found.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"\nOrder {index}:")
        for key, value in order.items():
            print(f"{key.capitalize()}: {value}")


# --------------------------
# FUNCTION: UPDATE ORDER
# --------------------------
def update_order():
    view_orders()
    if not orders:
        return

    order_no = int(input("\nEnter order number to update: "))

    if 1 <= order_no <= len(orders):
        order = orders[order_no - 1]

        print("\nLeave blank to keep old value.")

        customer_name = input("Enter new customer name: ")
        product_name = input("Enter new product name: ")
        quantity = input("Enter new quantity: ")
        price = input("Enter new price: ")

        if customer_name:
            order["customer_name"] = customer_name
        if product_name:
            order["product_name"] = product_name
        if quantity:
            order["quantity"] = int(quantity)
        if price:
            order["price"] = float(price)

        order["total"] = order["quantity"] * order["price"]

        print("\n Order updated successfully!")
    else:
        print("Invalid order number!")


# --------------------------
# FUNCTION: DELETE ORDER
# --------------------------
def delete_order():
    view_orders()
    if not orders:
        return

    order_no = int(input("\nEnter order number to delete: "))

    if 1 <= order_no <= len(orders):
        orders.pop(order_no - 1)
        print("\n Order deleted successfully!")
    else:
        print("Invalid order number!")


# --------------------------
# MAIN MENU LOOP
# --------------------------
while True:
    print("\n==============================")
    print("  ONLINE ORDER MENU (CRUD)    ")
    print("==============================")
    print("1. Create Order")
    print("2. View Orders")
    print("3. Update Order")
    print("4. Delete Order")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_order()
    elif choice == "2":
        view_orders()
    elif choice == "3":
        update_order()
    elif choice == "4":
        delete_order()
    elif choice == "5":
        print("\nExiting... Thank you!")
        break
    else:
        print("Invalid choice, please try again.")
