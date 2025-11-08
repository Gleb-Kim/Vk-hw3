def extra_letter(a: str, b: str) -> str:
    hash_map_b = {}
    for char in b:
        hash_map_b[char] = hash_map_b.get(char, 0) + 1
    for char in a:
        if char in hash_map_b:
            hash_map_b[char] -= 1
    for letter, count in hash_map_b.items():
        if count > 0:
            return letter
    return ""


print(extra_letter("uio", "oeiu"))
