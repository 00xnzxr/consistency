def count_even(nums):
    counter=0
    for i in nums:
        if i % 2 == 0:
            counter+=1
    return counter 


nums=[1, 2, 3, 4, 5]
count_even(nums)
print(count_even(nums))
