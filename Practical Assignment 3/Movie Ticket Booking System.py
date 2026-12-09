# Q1: Movie Ticket Booking System using a class

class TicketBooking:
    def __init__(self, name, tickets, price):
        # Validate name
        if name.strip() == "":
            raise ValueError("Customer name should not be empty.")
        # Validate tickets
        if tickets <= 0:
            raise ValueError("Number of tickets should be greater than 0.")
        # Validate price
        if price <= 0:
            raise ValueError("Ticket price should be greater than 0.")

        self.name = name
        self.tickets = tickets
        self.price = price

    # Calculate total cost
    def total_cost(self):
        return self.tickets * self.price

    # Display booking details
    def display(self):
        print("\n--- Booking Details ---")
        print("Customer Name :", self.name)
        print("Tickets       :", self.tickets)
        print("Ticket Price  :", self.price)
        print("Total Cost    :", self.total_cost())


try:
    name = input("Enter customer name: ")
    tickets = int(input("Enter number of tickets: "))
    price = float(input("Enter ticket price: "))

    booking = TicketBooking(name, tickets, price)
    booking.display()

except ValueError as e:
    # Handles both our custom errors and invalid input type
    print("Error:", e)