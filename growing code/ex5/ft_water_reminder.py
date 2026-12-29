def ft_water_reminder():
    ask = input("Days since last watering: ")
    x = int(ask)
    if x > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")