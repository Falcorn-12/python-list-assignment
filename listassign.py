#Create an empty list
my_list = []

#Add the elements: 10, 20, 30, 40
my_list.extend([10, 20, 30, 40])

#Insert the value 15 at the second position
my_list.insert(1, 15)

#Extend with [50, 60, 70]
my_list.extend([50, 60, 70])

#Remove the last element
my_list.pop()

#Sort in ascending order
my_list.sort()

#Find and print the index of value 30
index_30 = my_list.index(30)
print("Sorted list:", my_list)
print("Index of 30:", index_30)