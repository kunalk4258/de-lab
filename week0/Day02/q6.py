# average(nums), which returns 0 for an empty list.

nums = list(map(int,input("Enter the numbers : ").split()))

def average(nums):

    avg = 0

    if not nums:
        return 0  
    else:
        avg = sum(nums)/(len(nums))

    return avg

avg = average(nums)

print(avg)