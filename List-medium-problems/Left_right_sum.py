nums =[1,3,5,2,2]
for i in range(len(nums)):
    left = 0
    right = 0
    for j in range(i): 
        left +=nums[j]
    for k in  range(i+1,len(nums)):
        right +=nums[k]

    print("index",i)
    print("left sum: ",left)
    print("left sum: ",right)