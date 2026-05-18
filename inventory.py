#List of Products 

inventory = {
    "laptop": {
        "price": float(999.99),
        "quantity": int(5)
    },
    "mouse": {
        "price": float(29.99),
        "quantity": int(9)
    },
    "monitor":{
        "price": float(119.99),
        "quantity": int(25)
    },
    "keyboard":{
        "price": float(189.99),
        "quantity": int(30)
    }

}

#Display full inventory  
print ("=" * 40)
print ("             Inventory")
print ("="*40)


print (f"{'Product':<10} | {'Price':<10} | {'Quantity':<10} | {'Total':<10}")
print ("-" *45)

#Calculate the total value of inventry 
sum_total = float(0)
for key, value in inventory.items():

    total_value_product = float(value["price"]* value["quantity"])
    sum_total += total_value_product

    print(f"{key:<10} | ${value['price']:<10} | {value['quantity']:<10} | ${total_value_product:<12.2f}")  #print inside loop to repeat 

print(f"{' ' *40}${sum_total:.2f}")  #tprint outside loop to run it once 

#Look up product 
print("=" *40)
print("            Find a product")
print("-" *40)

search = input ("Enter product:")
product = inventory.get (search)

if product:
    print (f"Product Found!!")

    for key, value in product.items():
        if key == "price":
            print (f"{key}: ${value}")
        else:
            print (f"{key}:{value}")
else:
    print ("Not found ")

#//Update quantity of product
print ("=" * 40)
print ("           Restocking ")
print ("-" * 40)

search = input ("Enter product: ")
new_quantity= int(input ("Enter restock quantity: "))
inventory[search]['quantity'] += new_quantity

print (f"the new quantity for {search} is {inventory[search]['quantity']}")

#Low stock items
print ("=" * 40)
print ("            Low stock items")
print ("=" * 40)

low_stock_items = set()

for key, value in inventory.items():
    if value['quantity'] < 10:
        low_stock_items.add (key)
    
for item in low_stock_items:
    print (f" Product: {item}")
