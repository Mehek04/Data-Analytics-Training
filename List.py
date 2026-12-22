fruits=["apple","banana","cherry",1,2.3]
print(type(fruits)) 
print(fruits[1:3])
print(fruits[-2])
print(fruits[2:4])
print(fruits[::-1])
print(fruits[-1:-4:-1])

fruits=["apple","banana","cherry",1,2.3]
fruits[0],fruits[3]=fruits[3],fruits[0]
print(fruits)

#add at 2nd pos
print(fruits.insert(2, "mango"))
print(fruits)

#remove 3rd pos val
print(fruits.pop(3))
print(fruits)


# multiply list values
a= [1,2,3,4,5]
mul=1
for i in (a):
    mul*=i
print(mul)

# largest no from list
a= [1,2,3,4,5]
max=a[0]
for i in (a):
    if i>max:
        max=i
print(max)

# smallest
a= [1,2,3,4,5,0]
min=a[0]
for i in(a):
    if i<min:
        min=i
print(min)

a=input("enter numbers: ").split()
print(a)
b= [int(i) for i in a if int(i)<2]
print(b)

# taking input as a list
a=list(map(int, input("enter numbers: ").split()))
print(a)
c=[i for i in a if i<3]
print(c)

a = [10, 20, 30]

b = a
b.append(40)

print("A:", a)
print("B:", b)
