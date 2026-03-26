# n = int(input())
# arr = list(map(int, input().split()))

# res = 0
# for x in arr:
#     res ^= x

# print(res)

N = int(input())
nums = list(map(int, input().split()))
no_duplicate_nums = set(nums)
no_duplicate_num = sum(no_duplicate_nums) * 2 - sum(nums)
print(sum(no_duplicate_nums))