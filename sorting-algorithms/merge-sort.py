def merge(nums, left, right):
    if left[-1] <= right[0]:
        nums[:] = left + right
    
    leftSize = len(left)
    rightSize = len(right)
    
    i = 0
    j = 0
    
    while i < leftSize and j < rightSize:
        if left[i] <= right[j]:
            nums[i+j] = left[i]
            i += 1
        else:
            nums[i+j] = right[j]
            j += 1
            
    while i < leftSize:
        nums[i+j] = left[i]
        i += 1
    
    while j < rightSize:
        nums[i+j] = right[j]
        j += 1

def mergeSort(nums):
    size = len(nums)
    
    if size <= 1:
        return
    
    mid = size // 2
    left = nums[:mid]
    right = nums[mid:]
    
    mergeSort(left)
    mergeSort(right)
    
    merge(nums, left, right)
    
def main():
    nums = [6,3,4,1,5,2,7,0,2]
    mergeSort(nums)
    print(nums)
    
main()
