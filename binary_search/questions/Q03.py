# find the smallest letter greater than the target
'''
given a chahacters letter that is sorted in non-descending order and the character target
return the smallest character in the array that is greater than the target
example: if target = 'z' , letters =['a','b'], output= a
letters = ['c','f','j'], target = 'a' output = c
'''

def smallest_char(arr,target):
    start = 0
    end = len(arr) - 1

    while start <= end:
        mid = start + (end-start)//2
        print(arr[mid])
        if target < arr[mid]:
            end = mid -1
        else:
            start = mid + 1

    print("final result",f'{start} {start % len(arr)}')
    return arr[start % len(arr)]

print(smallest_char(['d','e','g'],'f'))