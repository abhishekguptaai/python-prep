amount = int(input("Refund kitne rupaye ka hai? "))
fraud = input("Kya fraud lag raha hai? (yes/no): ")

if amount <= 500 and fraud == "no":
    print("AI Auto-Refund  APPROVED")
else:
    print(" ROK DO: Manager ko bhejo")
    
