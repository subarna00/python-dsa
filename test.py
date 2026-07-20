# bubble sort
def bubbleSort(nums: list[int]) -> list[int]:
    n = len(nums)

    for i in range(n):
        isSwap = False
        for j in range(n-i-1):
            print(i,j,n-i-1)
            if nums[j] > nums[j+1]:
                temp = nums[j]
                nums[j] = nums[j+1]
                nums[j+1] = temp
                isSwap = True
        
        if not isSwap:
            break
    
    return nums



def insertionSort(nums: list[int])-> list[int]:
    n = len(nums)

    for i in range(1,n):
        key = nums[i]
        j = i-1
        print(f" top key {key},i={i}, j = {j}")
        while j>=0 and nums[j]>key:
            print(f"inside while:nums: {nums[j]} , {nums[j+1]} swapping")
            nums[j+1]=nums[j]
            j = j-1
            print(f"{nums[j+1]} , {nums[j]} while ended")

        nums[j+1] = key
        print(f"for ended for i {i} ")
        print("------------------------------- ")
    
    return nums

def selectionSort(nums: list[int])-> list[int]:
    n = len(nums)

    for i in range(n):
        mn = nums[i]
        ind = i
        for j in range(i+1,n):
            if nums[j]<mn:
                mn = nums[j]
                ind = j
        temp = nums[i]
        nums[i] = nums[ind]
        nums[ind] = temp
    return nums


# print(bubbleSort([4,3,7,2,6]))
# print(insertionSort([4,3,7,2,6]))
print(selectionSort([4,3,7,2,6]))

