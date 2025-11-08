def feed_animals(animals: list[int], food: list[int]) -> int:
    if len(animals) == 0 or len(food) == 0:
        return 0
    animals.sort()
    food.sort()
    count = 0
    for f in food:
        if f >= animals[count]:
            count += 1
        if count == len(animals):
            break
    return count


print(feed_animals([8, 2, 3, 2], [1, 4, 3, 8]))
