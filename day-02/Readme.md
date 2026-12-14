### Step -1 Python Data Structures

1. List
    Create a list
    Acess item from the list
    Add item in the list
    update item in the list
    Delete item in the list 

Real world example: Real-world use: Shopping carts, product catalogues, user lists.

2. Python
   A tuple is ordered but immutable (you cannot modify its elements after creation).
   coordinates = (28.6139, 77.2090)

    print(coordinates[0])
    print(coordinates[1])

3. Set
   A set stores unique values. Duplicate values are automatically removed.

   categories = {"Electronics", "Clothing", "Electronics", "Books"}

    print(categories)

    categories.add("Furniture")

    print(categories)

4. Dictionary
    A dictionary stores data in key-value pairs.

    This is particularly important for backend development.
    product = {
        "id": 101,
        "name": "Laptop",
        "price": 55000,
        "stock": 10
    }

    print(product["name"])
    print(product["price"])

    # Update price
    product["price"] = 60000

    # Add a new field
    product["brand"] = "Dell"

    print(product)


### Step 2. For and While Loops

Loops help us execute code repeatedly.
1. For loop
    Suppose we have five products and want to print their names.
    products = ["Laptop", "Mobile", "Mouse", "Keyboard", "Monitor"]

    for product in products:
        print(product)
2. range()
   range() generates a sequence of numbers.
   for i in range(1, 6):
    print(i)
3. enumerate()
   This is very useful when you need both the index and the value.
   
   products = ["Laptop", "Mobile", "Mouse"]  
   for index, product in enumerate(products):
    print(index, product)
2 Mouse


4. While loop
   A while loop executes as long as its condition is true.

   count = 1

    while count <= 5:
        print(count)
        count += 1

### Step 3. List Comprehension

List comprehension allows you to create a new list in a single line.

Traditional approach:

numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)

Using list comprehension:

numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)

Filtering using comprehension
Suppose we want only products costing more than ₹1,000.

prices = [500, 1500, 2500, 800, 5000]

expensive_products = [
    price for price in prices if price > 1000
]

print(expensive_products)


### Step 4. Sorting, Filtering and Searching

These operations are essential for backend APIs.

Consider this product dataset:

products = [
    {"id": 1, "name": "Laptop", "price": 55000, "stock": 10},
    {"id": 2, "name": "Mobile", "price": 25000, "stock": 5},
    {"id": 3, "name": "Mouse", "price": 500, "stock": 20},
    {"id": 4, "name": "Keyboard", "price": 1500, "stock": 8},
    {"id": 5, "name": "Monitor", "price": 12000, "stock": 3}
]

A. Filtering
Find products costing more than ₹10,000.

result = [
    product for product in products
    if product["price"] > 10000
]

print(result)

B. Sorting
Sort products by price (low to high).

sorted_products = sorted(
    products,
    key=lambda product: product["price"]
)

for product in sorted_products:
    print(product["name"], product["price"])

For high to low:

sorted_products = sorted(
    products,
    key=lambda product: product["price"],
    reverse=True
)

C. Searching
Find a product by its name.

search_name = "Laptop"

result = next(
    (product for product in products
     if product["name"].lower() == search_name.lower()),
    None
)

print(result)

None means no matching product was found.