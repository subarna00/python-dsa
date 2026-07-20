'''
Q4. Find first and last position of element in sorted array
Example: nums = [1,2,3,4,5,5,5,8] target=5 output=[4,6]
'''

def first_and_last_position(arr, target):
    ans = [-1,-1]
    ans[0] = return_index_of_target(arr, target,True)
    if ans[0] != -1:
        ans[1] = return_index_of_target(arr, target,False)

    return ans

    
def return_index_of_target(arr, target,findStartIndex):
    start = 0
    end  = len(arr) -1
    ans = -1
    while start <= end:
        mid = start + (end - start) //2

        if target < arr[mid]:
            end = mid -1
        elif target > arr[mid]:
            start = mid +1
        else:
            ans = mid
            if findStartIndex:
                end = mid -1
            else:
                start = mid + 1

    return ans


print(first_and_last_position([1,2,3,4,5,5,5,5,5,8],5))