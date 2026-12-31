nums = [0, 1, 0, 3, 12, 0, 5]
var = 0
for i in range(len(nums)):
    if nums[i] != 0:
        nums[var] = nums[i]
        var +=1

while var < len(nums):
    nums[var] = 0
    var+=1
print(nums)