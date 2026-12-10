class Inventory:

  def __init__(self):
    # Dictionary to store items: {item_id: {"item_name": ..., "stock_count": ..., "price": ...}}
    self.items = {}

  def add_item(self, item_id, item_name, stock_count, price):
    self.items[item_id] = {
        "item_name": item_name,
        "stock_count": stock_count,
        "price": price,
    }

  def update_item(self, item_id, stock_count, price):
    if item_id in self.items:
      self.items[item_id]["stock_count"] = stock_count
      self.items[item_id]["price"] = price
    else:
      print("Item not found in inventory.")

  def check_item_details(self, item_id):
    if item_id in self.items:
      item = self.items[item_id]
      print(
          f"ID: {item_id} | Name: {item['item_name']} | Stock:"
          f" {item['stock_count']} | Price: {item['price']}"
      )
    else:
      print("Item not found in inventory.")


# Create inventory object
store = Inventory()

# 1. Add items
store.add_item("I001", "Maize Flour 2kg", 50, 180)
store.add_item("I002", "Cooking Oil 1L", 30, 320)

# 2. Check item details
store.check_item_details("I001")
store.check_item_details("I002")

# 3. Update an item's stock and price
store.update_item("I001", 45, 185)

# 4. Check updated details
store.check_item_details("I001")
