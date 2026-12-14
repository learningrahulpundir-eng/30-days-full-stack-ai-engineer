#### Assignment: Product Management System
# Requirements
# - Store at least five products.
# - Display all products.
# - Search by product ID.
# - Filter products where price is greater than ₹10,000.
# - Find products with stock greater than 5.
# - Sort products by price (ascending).
# - Find the most expensive and cheapest product.
# - Calculate total inventory value.
# - Count total products.
# - Display all product names using list comprehension.


products =[
    {"id": 1, "name": "Laptop", "price": 55000, "stock": 10},
    {"id": 2, "name": "Smartphone", "price": 15000, "stock": 20},
    {"id": 3, "name": "Headphones", "price": 2000, "stock": 15},
    {"id": 4, "name": "Monitor", "price": 12000, "stock": 5},
    {"id": 5, "name": "Keyboard", "price": 1500, "stock": 8}
]

# Display all products name
for product in products:
    print(product["name"])

# Search by product ID
def search_product(id):
    return next((product for product in products if product["id"] == id), None)

product_found = search_product(3)
print(f"Product with ID {3}: {product_found}")

# Filter products where price is greater than ₹10,000
expensive_products = [product for product in products if product["price"] > 10000]
print("Products with price greater than ₹10,000:", expensive_products)

# Find products with stock greater than 5
stocked_products = [product for product in products if product["stock"] > 5]
print("Products with stock greater than 5:", stocked_products)

# Sort products by price (ascending)
sorted_products = sorted(products, key=lambda product: product["price"])
print("Products sorted by price (ascending):", sorted_products)

# Sort products by price (descending)
sorted_products_desc = sorted(products, key=lambda product: product["price"], reverse=True)
print("Products sorted by price (descending):", sorted_products_desc)

# Find the most expensive and cheapest product
most_expensive_product = max(products, key=lambda product: product["price"])

cheapest_product = min(products, key=lambda product: product["price"])
print("Most expensive product:", most_expensive_product)

print("Cheapest product:", cheapest_product)

# Calculate total inventory value
total_inventory_value = sum(product["price"] * product["stock"] for product in products)
print("Total inventory value:", total_inventory_value)

# Count total products
total_products = len(products)
print("Total number of products:", total_products)

# Display all product names using list comprehension
product_names = [product["name"] for product in products]
print("All product names:", product_names)