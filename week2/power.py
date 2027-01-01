total = 0
for i in range(3):
    name = input("Appliance name: ")
    watts = float(input("Watts: "))
    hours = float(input("Hours per day: "))
    units = watts * hours * 30 / 1000
    print(name, "monthly units:", units)
    total += units

print("Total monthly units:", total)
