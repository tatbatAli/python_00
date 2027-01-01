def ft_count_harvest_iterative() -> None:
    days_until_harvest = int(input("Days until harvest: "))
    i = 1
    while (i <= days_until_harvest):
        print(f"Day {i}")
        i += 1
    print("Harvest time!")
