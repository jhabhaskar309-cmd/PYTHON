3. #a.update({"friends":}) - update the dictonary with the supplied key-value pairs.
marks = {
         "bhaskar": 100,
         "deba": 99,
         "pintu": 98,
         97 : "priya"
}
marks.update({"pintu": 100 , "shrasti": 96})
print(marks)


4. #a.get("name") - returns the value of a specified keys(and value is returned.
print(marks.get("bhaskar"))

print(marks.get("bhaskar2"))   #prints none


print(marks["bhaskar"])
print(marks["bhaskar2"])       #returns an error
