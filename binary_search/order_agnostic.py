def order_agnostic_binary_search(arr, target):
    start = 0
    end = len(arr) - 1

    isAsc = arr[start] < arr[end]

    while start <= end:
        mid = start + (end - start) // 2

        if arr[mid] == target:
            return mid
        if isAsc:
            if target < arr[mid]:
                end = mid -1
            else:
                start = mid + 1
        else:
            if target > arr[mid]:
                end = mid -1
            else:
                start = mid + 1

    
    return -1
        
print(order_agnostic_binary_search([1,2,3,4,5,6,7,8],3))
print(order_agnostic_binary_search([8,7,6,5,4,3,2,1],3))