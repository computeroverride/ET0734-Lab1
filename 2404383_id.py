file = open("/home/devasc/ET0734-Lab1/devices", "r")

for line in file:
    print(line.strip())

file.close()
