# Write a program to perform the following operations: 
# 1. Create a tuple with different datatypes
#  2. Create another tuple of integers 
#  3. Create a new tuple by adding 9 to the previous tuple
#  4. Count the occurrences of an element in the tuple 
#  5. Perform slicing on the tuple

a = (1,True,"Hello","0.5", 6, 7, 7, 7)
b = (2,3,4,5,6)

d = int(input("Enter an element: "))

count = 0
for i in a:
    if i == d:
        count += 1
print(f"The number of occurences is {count}")

print("You cannot add anything into an old tuple")

print(a[2:100])
