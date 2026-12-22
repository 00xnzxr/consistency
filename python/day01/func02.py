def replace_negatives(nums):
    for i in range(len(nums)):
        if nums[i] < 0:
            nums[i] = 0
    return nums


nums = [4, -2, 7, -9, 0, 3]
replace_negatives(nums)
print(nums)