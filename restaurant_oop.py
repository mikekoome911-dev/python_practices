# Object-oriented programming
class Restaurant:
    #the attributes
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    #the methods
    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, table_number):
        self.book_table.append(table_number)

    def customer_order(self, table_number, order):
        self.customer_orders.append({"table": table_number, "order": order})

     
    def print_menu(self):
        print("Menu:", self.menu_items) 

    def print_table_reservation(self):
        print("Booked Tables:", self.book_table)

    def print_customer_orders(self):
        print("Customer Orders:", self.customer_orders)    

# creating restaurant object
my_restaurant = Restaurant()

#Adding items to the menu
my_restaurant.add_item_to_menu("Juice Ugali", 100)
my_restaurant.add_item_to_menu("Ugali Pilau", 120)
my_restaurant.add_item_to_menu("Rice Omena", 150)
my_restaurant.add_item_to_menu("Ugali Porridge", 200)

#Make table reservations
my_restaurant.book_tables(1)
my_restaurant.book_tables(2)
my_restaurant.book_tables(3)

#Take customer orders
my_restaurant.customer_order(1, "Juice Ugali")
my_restaurant.customer_order(3, "Ugali Porridge")
my_restaurant.customer_order(2, "Ugali Pilau")

#Print the result
my_restaurant.print_menu()
my_restaurant.print_table_reservation()
my_restaurant.print_customer_orders()