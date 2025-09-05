# 1. Dict.keys() :- Return all the keys 

student = {
    "name" : "yash ostwal",
    "subject" : "maths",
    "marks" : 95
}
print(student.keys())  # We can conert it in any data type 

# 2. Dict.values :- Return all the values 

student = {
    "name" : "yash ostwal",
    "subject" : "maths",
    "marks" : 95
}
print(student.values())
print(list(student.values()))

# 3. Dict.items() :- Return all the (key,value pairs) as tuple 

student = {
    "name" : "yash ostwal",
    "subject" : "maths",
    "marks" : 95
}
print(student.items())

# 4. Dict .get("key") :- Return the key according to the value

student = {
    "name" : "yash ostwal",
    "subject" : "maths",
    "marks" : 95
}
print(student.get("name"))         # yash ostwal
#print(student["name2"])            # error
print(student.get("name2"))        # None

# 5. Dict.update() :- Insert the specified item to the dictionary 

student = {
    "name" : "yash ostwal",
    "subject" : "maths",
    "marks" : 95
}
student.update({"city" : "Pune"})
print(student)