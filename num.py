def find_missing_numbers(nums, n):
    return list(set(range(1, n + 1)) - set(nums))
nums = [1, 2, 4, 5]
n = 5
print(find_missing_numbers(nums, n))  
