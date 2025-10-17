charge = 0.00
numChars = 8         
color = "gold"       
woodType = "oak"     

charge = 35.00

if numChars > 5:
    charge += (numChars - 5) * 4

if woodType.lower() == "oak":
    charge += 20

if color.lower() == "gold":
    charge += 15

print(f"The charge for this sign is ${charge:.2f}")
