numbers = list(map(int, input().split()))
leaders = []

for i in range(len(numbers)):
    leader = False
    for j in range(i+1,len(numbers)):
        if numbers[i] > numbers[j]:
           leader = True
        else:
            leader = False
            break

    if leader == True:
        leaders.append(numbers[i])

leaders.append(numbers[len(numbers)-1])
print(leaders)