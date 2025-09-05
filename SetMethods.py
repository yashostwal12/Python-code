                               # Set Methods #

# 1. set.add(el) :- Adds am element 
collection = set()
collection.add(1)
collection.add(2)
print(collection)

# 2. set.remove(el) :- Removes an element

collection = set()
collection.add(1)
collection.add(2)
collection.remove(1)
print(collection)

# 3. set.clear() :- Empties all the set
collection = set()
collection.add(1)
collection.add(2)
collection.clear()
print(collection)

# 4. set.pop :- Remove a random value()

collection = {"hello","World","Aple","Mango","Cricket"}

print(collection.pop())                # It always pops the different value 
print(collection.pop())

# 5. set.union(set2) :- Combine both set value and return new 

set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))

# 6. set.intersection(set2) :- Combine common value and return new 

set1 = {1,2,3}
set2 = {3,4,5}
print(set1.intersection(set2))
print(set1)
print(set2)