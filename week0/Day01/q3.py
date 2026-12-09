# For [4, 9, 1, 7], find the max, min and average using a loop.

arr = [4, 9, 1, 7]

maxi = arr[0]
mini = arr[0]
sum = 0

for i in arr:

    if(i > maxi):
        maxi = i

    if(i < mini):
        mini = i

    sum += i 

print(maxi)
print(mini)
avg = sum/len(arr)
print(avg)