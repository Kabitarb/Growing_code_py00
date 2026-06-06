def harvest(count, days):
    if (count > days):
        print("Harvest times!")
    else:
        print(f"Days: {count}")
        harvest(count+1, days)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    count = 1
    harvest(count, days)
