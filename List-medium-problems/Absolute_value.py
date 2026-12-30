nums = [2, 5, 8, 14, 15, 18]
target = 6
res = []
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if abs(nums[j] - nums[i]) == target:
            print(nums[i],nums[j])

