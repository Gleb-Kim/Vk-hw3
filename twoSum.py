def two_sum(data: list[int], target: int) -> list[int]:
    cache = {}
    for i in range(len(data)):
        cache[data[i]] = i
    for i in range(len(data)):
        diff = target - data[i]
        if diff in cache:
            return [i, cache[diff]]
    return []


print(two_sum([1, 2, 4, 5], 7))
