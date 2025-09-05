# 1. Adding element to the list:- list.append()
list = [2,3,1]
list.append(4)
print(list)

# 2. Sorting the element in Ascending Order:- list.sort()
list = [2,3,1]
list.sort()
print(list)

# 3. Sorting the element in the Descending Order:- list.sort(reverse=True)
list = [2,1,3]
list.sort(reverse=True)
print(list)

# 4. Reversing the list:- list.reverse()
list = [2,3,1]
list.reverse()
print(list)

#5. Inserting the element at particular the index:- list.insert(idx,val)
list = [2,3,1]
list.insert(3,5)
print(list)

# 6. Remove first occurence of element:- list.remove(occurence at the index)
list = [2,1,3,1]
list.remove(1)
print(list)

# 7. Remove the element at the particular index:- list.pop(idx)
list = [2,3,4,5]
list.pop(1)
print(list)