email = input("Apna email daalo: ").strip()
if "@" in email:
    pos =  email.find("@")
    username = email[0:pos]
    print(f"sahi email! welcome {username}!")
else:
    print("Galat email! @ nahi hai. ") 
