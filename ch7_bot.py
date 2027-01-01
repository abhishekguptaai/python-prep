while True:
    msg = input("AI ko kya bolna hai? ")

    if msg == "":
        print("Khali message skip kiya!")
        continue

    if msg == "band":
        print("AI Bot band ho gaya.")
        break

    print("AI ne suna:", msg)
