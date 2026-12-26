# python weight converte

weight = float(input("Enter the weight :"))
unit = input("Kilograms or pounds ? (K or L)").upper()

#conversion
if unit == "K":
    weight = weight * 2.205
    unit = "lbs"
    print(f"the weight lbs is {weight} {unit}")

elif unit == "L":           
    weight = weight / 2.205
    unit = "kgs"
    print(f"the weight kgs is {weight} {unit}")

else:
    print(f"{unit} is not valid")
