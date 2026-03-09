from Product import Product
from ProductManager import ProductManager

manager = ProductManager()

p1 = Product("Gaming Laptop", 1200, 3)
p2 = Product("Phone", 500, 10)
p3 = Product("Tablet", 300, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

manager.display_products()

print("Total inventory value:", manager.total_inventory_value())