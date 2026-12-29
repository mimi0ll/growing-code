def  ft_count_harvest_recursive(day, days):
    days = int(input("Days until harvest: "))

    def count_days(day):
        if day > days:
            return

        print("Day", day)
        count_days(day + 1, days)
    count_days(1)
    print("Harvest time!")
