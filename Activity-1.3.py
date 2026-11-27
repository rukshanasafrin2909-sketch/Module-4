List = [4, 5, 1, 2, 9, 7, 10, 8, 3, 6]
print("Original List :", List)
  
# variable to store the sum of 
# the list
count = 0
  
# Finding the sum
for i in List:
    count += i
      
# divide the total elements by
# number of elements
avg = count/len(List)
  
print("sum = ", count)
print("average = ", avg)

# Sorting the elements of the list
List.sort()
 
# printing the first element
print("Smallest element is:", List[0])

# printing the last element
print("Largest element is:", List[-1])