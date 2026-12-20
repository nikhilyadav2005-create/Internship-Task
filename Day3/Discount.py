amount = float(input("Enter amount: "))
if amount < 1000:
    discount = 5
elif amount < 2000:
    discount = 10
elif amount < 4500:
    discount = 15
else:
    discount = 20
print("Discount:", discount, "%")
print("Final amount:", amount - amount * discount / 100)
