rate = {"aalu": 30, "pyaz": 40}
rate["pyaz"] = 50
rate["mirch"] = 20
print(rate)
print(rate["pyaz"])
print(rate.get("mirch", "nahi hai"))
print(rate.get("palak", "nahi hai"))

