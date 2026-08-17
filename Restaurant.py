menu = {
    'Biryani':180,
    'Chicken Fried Rice':150,
    'Chicken Noodles':140,
    'Veg Noodles':110,
    'Coke':40,
    'Ice Cream':60,
    'Gulab Jamun':50
}
print('welcome to SS Restaurant')
print('Biryani: Rs180\nChicken Fried Rice: Rs150\nChicken Noodles: Rs140\nVeg Noodles: Rs110\nCoke: Rs40\nIce Cream: Rs60\nGulab Jamun: Rs50')
order_total=0
item_1 = input('Enter the name of item you want to order=')
if item_1 in menu:
    order_total += menu[item_1]
    print(f'Your item {item_1} has been added to your order')
else:
    print(f'Ordered item {item_1} is not available')
another_order=input('Do you want to add another item? (Yes/No) ')
if another_order == 'Yes':
    item_2 = input('Enter the name of second item =')
    if item_2 in menu:
        order_total+= menu[item_2]
        print(f'Item {item_2} has been added to order')
    else:
        print(f'Ordered item {item_2} is not available')
print(f'The total amount of items is ₹{order_total}')
print('Thank you for your order')
print('Visit us again!')