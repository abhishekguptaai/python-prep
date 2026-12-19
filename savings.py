salary = float(input("12350: "))
kharcha = float(input("15000: "))
savings = salary - kharcha
print("Monthly savings:", savings)
yearly = savings * 12
print("Yearly savings:", yearly)

if savings > 0:
    print("Paisa bach raha hai!")
else:
    print("Kharcha zyada hai!")


