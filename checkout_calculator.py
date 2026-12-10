#Variables and Data types
shop = {
    "store_name": "Faulu",
    "tax_rate": 0.08,
    "free_bag_limit": 3,
    "is_store_open": True
}
#User Input and Type Conversion
first_name = (input("Enter your first name: "))
item_price = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity of the item: "))
member_status = input("Are you a loyal member? (yes/no): ")

#Arithmetic Operations
subtotal = item_price * quantity
tax_amount = subtotal * shop["tax_rate"]
total_cost = subtotal + tax_amount

#comparison and Logical Operators
gets_free_bag = quantity >= shop["free_bag_limit"]
is_member = member_status.lower() == 'yes'
gets_discount = is_member and subtotal >= 20.0

#multi-operator Expression and output
final_total = total_cost - (5.0 if gets_discount else 0.0)
print(f"Store Name: {shop['store_name']}")
print(f"first Name: {first_name}")
print(f"final_total: ${round(final_total, 2)}")
print(f"gets_free_bag: {gets_free_bag}")
print(f"gets_discount: {gets_discount}")

#cash payment & change calculation
cash_tendered = float(input("Enter cash tendered: "))
is_payment_enough = cash_tendered >= round(final_total, 2)
change_due = cash_tendered - round(final_total, 2)
print(f"is_payment_enough and change_due: {is_payment_enough}, ${round(change_due, 2)}")

#Inventory Update & Store status check
starting_stock = 50
remaining_stock  = starting_stock - quantity
needs_restock = remaining_stock < 10 or remaining_stock == 0
ready_for_next_customer = shop["is_store_open"] and remaining_stock > 0
print(f"remaining_stock: {remaining_stock}")
print(f"needs_restock: {needs_restock}")
print(f"ready_for_next_customer: {ready_for_next_customer}")


