# For [4, 9, 1, 7], find the max, min and average using a loop.

arr = [4, 9, 1, 7]

maxi = arr[0]
mini = arr[0]
total = 0

for i in arr:

    if(i > maxi):
        maxi = i

    if(i < mini):
        mini = i

    total += i 

print(maxi)
print(mini)
avg = total/len(arr)
print(avg)