List = list(map(int, input().split()))

missing_val =[]
start = List[0]
end =List[len(List)-1]
for i in range(start,end):
   if i in List:
      pass
   else:
      missing_val.append(i)

print("Original list: ",List)
print("Missing values: ",missing_val)