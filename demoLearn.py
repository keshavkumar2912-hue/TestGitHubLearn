print("Hello learning")
print("Hello learning again")

names = ("keshav", "rahul", "pooja")
comps = ("dell", "hp", "lenovo")

zipped = zip(names, comps)
for name, comp in zipped:
    print(f"{name}: {comp}")

