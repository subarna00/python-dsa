'''
Search in rotated array
'''

def rotated_array(arr,target):
    pivoit  = peakInMountain(arr)
    if target == arr[pivoit]:
        return pivoit

    ans =agnostic_search(arr,target,0, pivoit)
    if arr[ans] == target:
        return ans

    return agnostic_search(arr,target,pivoit + 1, len(arr) -1)
   

def peakInMountain(arr):
    start = 0
    end = len(arr) - 1

    while start < end:
        mid = start + (end - start) //2
        if arr[mid] > arr[mid + 1]:
            end = mid
        else:
            start = mid + 1

    return start

def agnostic_search(arr,target,start,end):
    ascending = arr[start] < arr[end]
    while start <= end:
        mid = start + (end - start) // 2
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


print(rotated_array([6,7,8,9,5,4,3,2,1], 2))