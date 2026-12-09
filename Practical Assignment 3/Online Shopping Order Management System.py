import threading


class Order:
    def __init__(self, order_id, product_name, quantity, available_stock):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.available_stock = available_stock
        self.is_placed = False

    def place_order(self):
        if self.order_id == "":
            raise ValueError("Invalid Order ID.")
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")
        if self.quantity > self.available_stock:
            raise ValueError("Ordered quantity is greater than available stock.")

        self.is_placed = True
        print("\n[Order Thread] Order placed successfully.")

    def update_stock(self):
        if self.is_placed:
            self.available_stock -= self.quantity
            print("[Stock Thread] Stock updated. Remaining stock:", self.available_stock)

    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("Product:", self.product_name)
        print("Quantity Ordered:", self.quantity)
        print("Updated Stock:", self.available_stock)


try:
    order_id = input("Enter Order ID: ").strip()
    product_name = input("Enter Product Name: ").strip()
    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    order = Order(order_id, product_name, quantity, stock)

    t1 = threading.Thread(target=order.place_order)
    t2 = threading.Thread(target=order.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    order.display_order()

except ValueError as e:
    print("Error:", e)