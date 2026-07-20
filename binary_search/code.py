def binary_search(arr: list[int], target: int):
    start = 0
    end = len(arr) - 1

    while start <= end:
        mid = start + (end - start) // 2

        if target < arr[mid]:
            end = mid - 1 
        elif target > arr[mid]:
            start = mid + 1
        else:
            return mid
    
    return -1

print(binary_search([1,2,3,4,6,7],7))