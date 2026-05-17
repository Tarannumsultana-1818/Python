# 1.Storing Restaurant informationn
store_info=('FoodZone','Hyderabad','9876543210')

print('Welcome to',store_info[0])
print('Location:',store_info[1])
print('Contact:',store_info[2])

#2. Create Menu

Menu={
'Pizza' : 250,
'Burger' :120,
'Pasta':180,
'Fries' :90,
'Coffee' : 80,
'Icecream' : 100
}
print("\n Available Menu:")
for item,price in Menu.items():
    print(item.capitalize(),"-",price)


#3. Membership Checking
members = {'F101', 'R101', 'J529', 'G192'}
member_id = input('\n Enter Membership: ').strip().upper()

if member_id in members:
    print('Welcome back Premium Customer')
    is_members = True

else:
    print('New member Added')
    members.add(member_id)
    is_members = False

#4. Take Customer Orders
cart=[]
print('\n Start Ordering')
print('Type "done" to stop ordering')

while True:
    item = input('Enter food item: ').strip().lower()

    if item == 'done':
        print("Order finished")
        break

    found = False
    for menu_item in Menu:
        if item == menu_item.lower():
            cart.append(menu_item)
            print(menu_item, 'added to order')
            found = True
            break

    if not found:
        print('Product not found')


#5. Display Ordered Items
print("\n Ordered items:",cart)

#6. Generate Bil
total=0
print('\n---------BILL--------')
unique_items=set(cart)

for item in unique_items:
    quantity = cart.count(item)
    price = Menu.get(item)
    item_total = quantity * price
    print(item.capitalize(), "x", quantity, "=", item_total)

    total += item_total   
print("Total items:", len(cart))
print('Totalbill:',total)

#7. Apply Membership Discount
if is_members:
    discount=total*0.10
    total = total-discount

#8. Display Final Bill
print('\n Final Amount:', total)


print("\n Thank you! Visit Again")