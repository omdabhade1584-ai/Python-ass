import sys
import threading
import time
import types

# =====================================================================
# 1. SIMULATING A PACKAGE AND MODULE IN A SINGLE FILE
# (In a real project, this section would be in `inventory_pkg/models.py`)
# =====================================================================

# Create a virtual package and module
pkg = types.ModuleType("inventory_pkg")
pkg.__path__ = []  # Marks it as a package
sys.modules["inventory_pkg"] = pkg

mod = types.ModuleType("inventory_pkg.models")
sys.modules["inventory_pkg.models"] = mod

# Define code to inject into the simulated module
module_code = """
class OutOfStockError(Exception):
    '''Custom Exception raised when requested stock exceeds available stock.'''
    def __init__(self, product_name, requested, available):
        self.message = f"Cannot sell {requested} of '{product_name}'. Only {available} left."
        super().__init__(self.message)

class Product:
    '''Product class with constructor and stock management.'''
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def update_stock(self, quantity):
        if self.stock + quantity < 0:
            raise OutOfStockError(self.name, abs(quantity), self.stock)
        self.stock += quantity
        return self.stock

    def __str__(self):
        return f"[{self.product_id}] {self.name} - ₹{self.price} (Stock: {self.stock})"
"""

# Execute the code inside the virtual module's namespace
exec(module_code, mod.__dict__)
pkg.models = mod


# =====================================================================
# 2. MAIN APPLICATION
# (In a real project, this would be your `main.py`)
# =====================================================================

# Import from our simulated package/module
from inventory_pkg.models import OutOfStockError, Product


class InventoryManager:

  def __init__(self):
    self.products = {}
    self.lock = threading.Lock()  # Prevents race conditions during threading

  def add_product(self, product):
    self.products[product.product_id] = product
    print(f"Added: {product}")

  def process_order(self, customer_name, product_id, quantity):
    """Thread-safe method to process customer purchases."""
    print(f"-> {customer_name} is trying to buy {quantity} unit(s)...")
    time.sleep(0.5)  # Simulate network/database delay

    # Lock ensures only one thread modifies stock at a exact moment
    with self.lock:
      try:
        product = self.products.get(product_id)
        if not product:
          raise KeyError(f"Product ID {product_id} not found.")

        remaining = product.update_stock(-quantity)
        print(
            f"✅ SUCCESS: {customer_name} bought {quantity}x {product.name}."
            f" Remaining: {remaining}"
        )

      except (OutOfStockError, KeyError) as e:
        print(f"❌ ORDER FAILED for {customer_name}: {e}")


# =====================================================================
# 3. EXECUTION WITH MULTITHREADING
# =====================================================================
if __name__ == "__main__":
  # Initialize Manager
  manager = InventoryManager()

  # Create Products using Constructor
  p1 = Product(101, "Wireless Mouse", 799, 5)
  p2 = Product(102, "Mechanical Keyboard", 2499, 2)

  manager.add_product(p1)
  manager.add_product(p2)
  print("-" * 50)

  # Create multiple threads simulating simultaneous customer orders
  t1 = threading.Thread(
      target=manager.process_order, args=("Customer A", 101, 3)
  )
  t2 = threading.Thread(
      target=manager.process_order, args=("Customer B", 101, 4)
  )  # Will trigger OutOfStockError
  t3 = threading.Thread(
      target=manager.process_order, args=("Customer C", 102, 2)
  )
  t4 = threading.Thread(
      target=manager.process_order, args=("Customer D", 999, 1)
  )  # Will trigger KeyError

  # Start all threads
  threads = [t1, t2, t3, t4]
  for t in threads:
    t.start()

  # Wait for all threads to finish
  for t in threads:
    t.join()

  print("-" * 50)
  print("Final Inventory State:")
  for prod in manager.products.values():
    print(prod)
