#1. 
dictionary = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture", "list of facts and figures"]
    }
print(dictionary)

#2. 
subjects = {
    "python","java","C++","python","javascript","java","python","java","C++","C"
}
print(len(subjects))     # 5 classrooms are required 

# 3. Write a program to enter marks of 3 subjects from the user and store them in dictionary .
#  starts with an empty dictiobnary and add one by one.Use subject name as key and marks as value 

marks = {}

x = int(input("enter phy : "))
marks.update({"phy" : x})
y = int(input("Enter chem : "))
marks.update({"chem" : y})
z = int(input("Enter math :"))
marks.update({"maths" : z})

print(marks)

# 4.write 9 and 9.0 as differnet value in the et 

values = {9,"9.0"}           #M1
print(values)
