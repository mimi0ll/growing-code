def  ft_plant_age():
    age = input("Enter plant age in days: ")
    x = int(age)
    if x > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")