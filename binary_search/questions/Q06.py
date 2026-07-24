'''
Find peak element in mountain array
'''

def peakInMountain(arr):
    start = 0
    end = len(arr) -1
   
    while start < end:
        mid = start + (end - start)//2
        if arr[mid] > arr[mid + 1 ]:
            end = mid
            
        else:
            start = mid + 1
            
        
    return start # return end too as both will be pointing same value

print(peakInMountain([0,1,2,3,4,5,6,6,6,6,6,3,2,1,0]))