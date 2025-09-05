# Write a program to ask the userr to enter name of their 3 fav movies and store it in list
 
movies = []
movie1 = input("Enter the name of first movie")
movie2 = input("Enter tthe name of second movie")
movie3 = input("Enter the name of the third movie")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print(movies)

# Write a program to check if lst contains palindrome of elements 

list1 = [1,3,3,1]
list2 = {1,2,3}

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("Palindrome")
else:
    print("Not a palindrome")


list1 = [1,3,3,1]
list2 = {1,2,3}

copy_list2 = list1.copy()
copy_list2.reverse()

if(copy_list2 == list2):
    print("Palindrome")
else:
    print("Not a palindrome")

# Write a program to count the number with the "A" Grade in following tuple
    # ( "C","D","A","A","B","B","A")

tup =  ("C","D","A","A","B","B","A")
print(tup.count("A"))

# Write a program to store the above values in a list and sort them form "A" to "D"

grade = ["C","D","A","A","B","B","A"]
grade.sort()
print(grade)
