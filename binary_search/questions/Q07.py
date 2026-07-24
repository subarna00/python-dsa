'''
Find element in mountain array
'''

def peakInMountain(arr):
    start = 0
    end = len(arr) - 1

    while start < end:
        mid = start + (end - start) // 2
        if arr[mid] > arr[mid + 1]:
            end = mid
        else:
            start = mid + 1

    return start


def binarySearch(arr, target, start, end):
    while start <= end:
        mid = start + (end - start) // 2
        ascending = arr[start] > arr[end]
        if arr[mid] == target:
            return mid
        if ascending:
            if arr[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
        else:
            if arr[mid] < target:
                end = mid - 1
            else:
                start = mid + 1

    return -1


def findInMountain(arr, target):
    peak = peakInMountain(arr)

    # search ascending part first
    result = binarySearch(arr, target, 0, peak)
    if result != -1:
        return result

    # then search descending part
    return binarySearch(arr, target, peak + 1, len(arr) - 1)


print(findInMountain([1, 3, 5, 7, 9, 8, 6, 4, 2], 6))
print(findInMountain([1, 3, 5, 7, 9, 8, 6, 4, 2], 9))
print(findInMountain([1, 3, 5, 7, 9, 8, 6, 4, 2], 10))
