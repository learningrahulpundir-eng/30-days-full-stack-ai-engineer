# List

my_list = [1, 2, 3, 4, 5]
print(my_list)

my_list.append(6)
print(my_list)

my_list.remove(3)
print(my_list)

my_list[1] = 20
print(my_list)

my_list.insert(2, 15)
print(my_list)

# Tuple
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)

my_tuple = my_tuple[0];
print(my_tuple)

# Set
my_set = {1, 2, 3, 4, 5, 3,2}
remove_set = set(my_set)
print(my_set)

# Dictionary
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print(my_dict)

my_dict["age"] = 31
print(my_dict)  

my_dict["country"] = "USA"
print(my_dict)

my_dict.pop("city")
print(my_dict)

my_dict.clear()
print(my_dict)


my_list = [1, 2, 3, 4, 5]
for item in my_list:
    print(item)


my_dict = {"name": "Alice", "age": 30, "city": "New York"}

for key, value in my_dict.items():
    print(key, value)



#range

for i in range(5):
    print(i)

for i in range(2, 5):
    print(i)



personal_info = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "country": "USA"
}

for key, value in personal_info.items():
    print(f"{key}: {value}")

age = [25, 30, 35, 40, 45]
for i, a in enumerate(age):
    print(f"{i}: {a}")



numbers = [1, 2, 3, 4, 5]

doubled_numbers = [];

for number in numbers:
    doubled_numbers.append(number * 2)

print(doubled_numbers)

demo_dubleed_numbers = [number ** 2 for number in numbers]
print(demo_dubleed_numbers)



##  Filtering, sorting, and searching.

products = [
    {"id": 1, "name": "Laptop", "price": 55000, "stock": 10},
    {"id": 2, "name": "Mobile", "price": 25000, "stock": 5},
    {"id": 3, "name": "Mouse", "price": 500, "stock": 20},
    {"id": 4, "name": "Keyboard", "price": 1500, "stock": 8},
    {"id": 5, "name": "Monitor", "price": 12000, "stock": 3}
]


filtered_products = [product for product in products if product["price"] > 1000]
print("Filtered Products (Price > 1000):", filtered_products)


sorted_products = sorted(products, key=lambda product: product["price"])
print("Sorted Products by Price:", sorted_products)

sorted_products_desc = sorted(products, key=lambda product: product["price"], reverse=True)
print("Sorted Products by Price (Descending):", sorted_products_desc)

# searching for a product by name
search_name = "Mouse"

found_product = next((product for product in products if product["name"] == search_name), None)
if found_product:
    print(f"Product found: {found_product}")    