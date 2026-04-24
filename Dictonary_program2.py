# Dictonary
student = {
    "name" : "Aakash",
    "subject" : {"Maths" : 78,"Computer" : 88, "Hindi" : 80}
}

# print (student)
# print (student ["name"])
# print (student ["subject"])
# print (student["subject"] ["Maths"])
# print (student.keys())
# print (len(student))
# print ("Converting to list")
# print (list (student))
# print(student.values())
print(student.items())
student.update({"class" : 8, "Place" : "Bhagalpur"})
print (student)