# list program practice
print ("Hello list")
list1 = ["mada"]
#list2 = [1,2,3,4,5]

copy_list1 = list1.copy()
copy_list1.reverse()

if (copy_list1 == list1) :
    print ("list is palindrome")
else:
    print ("list is not palindrome")
