def ft_count_harvest_recursive():
    days_until_harvest = int(input("Days until harvest: "))
    count_recursive(days_until_harvest, 1)
    print("Harvest time!")


def count_recursive(n, i):
    if (i <= n):
        print(f"Day {i}")
        i += 1
        count_recursive(n, i)
    else:
        return
