'''
Find position of an element in a sorted array of infinite numbers.
'''


# safely read arr[i]; if i is past the end, pretend the value is +infinity
def get(arr, i):
    try:
        return arr[i]
    except IndexError:
        return float('inf')


def infiniteArray(arr,target):
    start = 0
    end = 1
    # expand the window until target is no longer past arr[end]
    # (out-of-bounds reads come back as inf, so this always terminates)
    while target > get(arr, end):
        tempStart = end + 1
        end = end + (end - start + 1) *2
        start = tempStart

    return binarySearch(arr,target,start,end)


def binarySearch(arr,target,start,end):
    while start <= end:
        mid = start + (end-start)//2
        if target < get(arr, mid):
            end = mid -1
        elif target > get(arr, mid):
            start = mid +1
        else:
            return mid

    return -1

print(infiniteArray([1,2,3,4,5,6,7,8,9,10,11,22,33,44,55,66,77,88],99))