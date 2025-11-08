def group_anagrams(mas: list[str]) -> list[list[str]]:
    groups = {}
    for s in mas:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        key = tuple(count)
        if key not in groups:
            groups[key] = []
        groups[key].append(s)
    return list(groups.values())


test1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
test2 = ["won", "now", "aaa", "ooo", "ooo"]
res1 = group_anagrams(test1)
res2 = group_anagrams(test2)
print(res1)
print(res2)
