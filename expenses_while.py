total = 0
count = 0
while True:
    amount = float(input("kharcha (0 = band): "))
    if amount == 0:
       break
    if amount < 0:
        print("Negative kharcha skip!")
        continue
    total = total + amount
    count = count + 1
print("total items:", count)
print("total kharcha:", total)
