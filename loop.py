def has_loop(lst, s):
    a = b = s
    while b in lst and lst[b] in lst:
        a = lst[a]
        b = lst[lst[b]]
        if a == b: return True
    return False

print(has_loop({1:2, 2:3, 3:4, 4:5}, 1))  # False
print(has_loop({1:2, 2:3, 3:4, 4:2}, 1))  # True