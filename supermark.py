import datetime

name = input("Can you please tell your name: ")
print("Time at the billing:", datetime.datetime.now().time())
print("Date at the billing:", datetime.date.today())

items = {
    'Rice': 100,
    'Red Gram': 210,
    'Green Gram': 145,
    'Sugar': 90,
    'oil(1-liter)': 110,
    'Cheese': 517,
    'Wheat Flour': 250,
    'Salt(1 pic)': 25,
    'Maggi(1pic)': 25,
    'Egg(Box(30))': 210
}

lists = '''
Rice       -> 1kg -> Rs:100
Red Gram   -> 1kg -> Rs:210
Green Gram -> 1kg -> Rs:145
Sugar      -> 1kg -> Rs:90
oil        -> 1lt -> Rs:110
Cheese     -> 1lr -> Rs:517
Wheat Flour-> 1kg -> Rs:250
Salt(1 pic)-> -   -> Rs:25
Maggi(1pic)->  -  -> Rs:25
Egg(Box(30))-> -  -> Rs:210
'''

totalprice = 0
ilist, qlist, plist = [], [], []

option = int(input("Enter option 1 to print list of items: "))
if option == 1:
    print(lists)

while True:
    buy = input("Press 1 to buy or 2 to exit: ")
    if buy == '2':
        break
    elif buy == '1':
        item = input("Enter the product you need to buy: ")
        quanty = int(input("Enter the quantity: "))
        if item in items:
            price = quanty * items[item]
            ilist.append(item)
            qlist.append(quanty)
            plist.append(price)
            totalprice += price
        else:
            print("The item you entered is not available in my store.")
    else:
        print("Invalid option!")

# Final billing
gst = (totalprice * 5) / 100
finalprice = totalprice + gst

print("\n--- Bill ---")
for i in range(len(ilist)):
    print(f"{ilist[i]} x {qlist[i]} = Rs {plist[i]}")
print(f"GST (5%): Rs {gst}")
print(f"Total: Rs {finalprice}")
print("<Thank You Come again>")