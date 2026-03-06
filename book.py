import json
with open("inventory.json","r") as f:
    inventory=json.load(f)
print(f"Total number of books currently in the file: {len(inventory)}")
new_book = {"title": "Atomic Habits", "author": "James Clear", "price": 14.99, "in_stock": True}
inventory.append(new_book)

with open('inventory.json', 'w') as file:
    json.dump(inventory, file, indent=4)
with open('inventory.json', 'r') as file:
    inventory = json.load(file)

for book in inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']:.2f}")