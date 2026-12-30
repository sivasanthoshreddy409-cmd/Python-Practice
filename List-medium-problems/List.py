numbers = [10, 20, 10, 30, 20, 10, 40, 20, 30, 30, 30]
dic = {}
for i in range(len(numbers)):
    if numbers[i] in dic:
        dic[numbers[i]] += 1
    else:
        dic[numbers[i]] = 1

print(dic)
reapet_num =0
high  = 0
for i in dic:
    if dic[i] > high:
        high = dic[i]
        reapet_num = i

print("most repeat num: ",reapet_num)
print("most freaqncy number: ",high)

second_high = 0
second_repeat = 0
for i in dic:
    if dic[i] < high and dic[i] > second_high:
        second_high = dic[i]
        second_repeat = i
print("most multiy time repeat num: ",second_repeat)
print("most multiy time freqency: ",second_high)





