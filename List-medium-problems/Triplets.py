numbers = [2, 4, 5, 6, 8, 1, 3, 7, 9, 10]
target = 15
for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        for k in range(j+1,(len(numbers))):
            if numbers[i] + numbers[j] + numbers [k] == target and (numbers[i] % 2 == 0 or numbers[j] % 2 == 0 or numbers[k] % 2 == 0) :
                print(numbers[i],numbers[j],numbers[k])