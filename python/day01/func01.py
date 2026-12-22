def double_elements(nums):
    for i in range(len(nums)):
        nums[i]=nums[i]*2

nums=[1, 2, 3, 4, 5]
double_elements(nums)
print(nums)