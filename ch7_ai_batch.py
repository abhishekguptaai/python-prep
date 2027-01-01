orders = [200, 800, 150, 1200, 400]
approved_count = 0

for amount in orders:
    if amount <= 500:
        print(amount, "-> Approved")
        approved_count = approved_count + 1
    else:
        print(amount, "-> Manager Check")
print("Total Approved:", approved_count)

