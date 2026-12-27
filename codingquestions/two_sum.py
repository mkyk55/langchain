# def two_sum(nums, target):
#     lookup = {}
#     for i, num in enumerate(nums):
#         if target - num in lookup:
#             return [lookup[target - num], i]
#         lookup[num] = i
#     return None


def two_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        current_sum = nums[left] + nums[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return None
    
print(two_sum([2, 7, 11, 15], 9))