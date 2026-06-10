arr=[1,2,3,4,5]

arr.append(0) #inserts at end 
print (arr)
arr.insert(0,100) #inserts at required position 
print(arr)
arr.pop() #deletes from end 
print(arr)
arr.remove(5) #removes first occurence of 5 
print(arr)
arr.append(0) #inserts at end 
print (arr)
arr.insert(0,100) #inserts at required position 
print(arr)
arr.pop(4)#removes the element of fourth position
print(arr)

#Linear Search - O (n)
target=4
for num in arr:
    if num==target:
        print(arr.index(num))

#Binary Search - works only for sorted arrays o(logn)
target2=90
left=0
right=len(arr)-1
for i in range(len(arr)):
    mid=(left+right)//2

    if(arr[i]==target2):
        print("Found at :", i )
        break
    elif(arr[i]<mid):
        right=mid-1
    elif(arr[i]>mid):
        left=mid+1
    else:
        print("Not found")
        break
    
    