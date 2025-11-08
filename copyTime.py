from math import lcm

def copy_time(n: int, x: int, y: int) -> int:
    if n == 0:
        return 0
    l = 0
    r = (n - 1) * max(x, y)
    while l + 1 < r:
        mid = (l + r) // 2
        if mid // x + mid // y < n - 1:
            l = mid
        else:
            r = mid
    return r + min(x, y)

def copy_time_lcm(n: int, x: int, y: int) -> int:
    if n == 0:
        return 0
    n -= 1
    lcm_xy = lcm(x, y)
    lcm_copies = lcm_xy // x + lcm_xy // y
    time = n // lcm_copies * lcm_xy
    n = n % lcm_copies
    if n > 0:
        time += copy_time(n, x, y)
    return time + min(x, y)


print(copy_time(13, 2, 4))
print(copy_time_lcm(13, 2, 4))
