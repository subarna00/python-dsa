# Q. Find the ceiling of the number in the given array
# [1,34,44,44,44,44,44,44,44,44,66,88,99,100,200]

def ceil_number(arr,target):
    start = 0
    end = len(arr) - 1

    if target > arr[end]:
        return -1

    while start <= end:
        mid = start + (end-start)//2
        print(arr[mid])
        if target < arr[mid]:
            end = mid -1
        elif target > arr[mid]:
            start = mid + 1
        else:
            return mid

    print("final result")
    return start

# everytime get ceil though match number
# def ceil_number(arr, target):
#     start, end = 0, len(arr) - 1
#     ans = -1                       # -1 means "no ceiling" (target bigger than everything)
#     while start <= end:
#         mid = start + (end - start) // 2
#         if arr[mid] >= target:
#             ans = mid              # candidate — but a smaller index might also qualify
#             end = mid - 1          # so keep looking LEFT
#         else:
#             start = mid + 1
#     return ans


print(ceil_number([1,34,44,44,44,44,44,44,44,66,88,99,100,200],40))