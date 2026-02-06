# write a code to search an element by "LINEAR APPROACH"
'''arr=list(map(int,input("Enter Elements with Spaces:").split()))
key=int(input("Enter Element to be searched:"))
found=False
for i in range(len(arr)):
    if arr[i]==key:
        print("Element is found at index:",i)
        found=True
        break
if not found:
    print("The Entered Element is not Found.")'''
    
# write a code to perfoem "BINARY SEARCH" in a sorted array and print the index value of first element
# USING FUNCTION
'''def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif key<arr[mid]:
            high = mid-1
        else:
            low=mid+1
    return -1
    

arr=list(map(int,input("Enter Sorted numbers with space:").split()))
key=int(input("Enter the Element to be searched:"))
result=binary_search(arr,key)
if result!=-1:
    print("Element found at index",result)
else:
    print("Element not found")'''

# USING SORTING FUNCTION   
'''def binary_search(arr1,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif key<arr[mid]:
            high = mid-1
        else:
            low=mid+1
    return -1
    

arr=list(map(int,input("Enter Sorted numbers with space:").split()))
key=int(input("Enter the Element to be searched:"))
arr1=arr.sort()
result=binary_search(arr1,key)
if result!=-1:
    print("Element found at index",result)
else:
    print("Element not found")'''
    
#write a code to perform "JUMP SEARCH" on a sorted array and print the index of searched element
'''import math 
def jump_search(arr,target):
    n=len(arr)
    if n==0:
        return -1
    step=int(math.sqrt(n))
    while arr[min(step,n)-1]<target:
        prev=step
        step += int(math.sqrt(n))
        if prev>=n:
            return -1 
    while arr[prev]<target:
        prev+=1
        if prev==min(step,n):
            return -1
    if arr[prev]==target:
        return prev
    return -1


arr=list(map(int,input("Enter Sorted numbers with space:").split()))
target=int(input("Enter the Element to be searched:"))
result=jump_search(arr,target)
print(f"target {target} found at index:{result}")'''

# USING SORTING FUNTION
'''import math 
def jump_search(arr,target):
    n=len(arr)
    if n==0:
        return -1
    step=int(math.sqrt(n))
    while arr[min(step,n)-1]<target:
        prev=step
        step += int(math.sqrt(n))
        if prev>=n:
            return -1 
    while arr[prev]<target:
        prev+=1
        if prev==min(step,n):
            return -1
    if arr[prev]==target:
        return prev
    return -1


arr=list(map(int,input("Enter Sorted numbers with space:").split()))
target=int(input("Enter the Element to be searched:"))
arr.sort()
result=jump_search(arr,target)
print(f"target {target} found at index:{result}")'''

