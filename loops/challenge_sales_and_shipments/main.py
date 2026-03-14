products = [
    ["Apples", 150],
    ["Bananas", 200],
    ["Oranges", 100],
    ["Mangoes", 120]
]

units_sold = [10, 20, 5, 8]
shipment_received = [5, 10, 3, 7]

for i in range(len(products)):
    products[i][1] -= units_sold[i]

for i in range(len(products)):
    products[i][1] += shipment_received[i]  

print("Final stock levels for all products:")
print(products)