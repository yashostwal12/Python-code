import re
match = re.search('abc','abcde')
print(match)

substitution = re.sub('abc','Yash','I am abc') #Substitute abc with Yash   
print(substitution)

text = "My number is 8767 and pin is 411046 fav number is 56 age is 18 8776"
digits = re.findall(r"\d+",text)   #Remember the syntax
print(digits)

text = "replace all spaces with hashtags"
new_text = re.sub(r"\s","#",text)
print(new_text)

text =" contact me at   yostwal1@gmail.com "
email = re.findall(r"[a-zA-Z0-9._%+-]+[0-9]@[a-zA-Z0-9_+%-]+\.[a-zA-Z]{2,}",text)    #Keep syntax in mind 
print(email)
