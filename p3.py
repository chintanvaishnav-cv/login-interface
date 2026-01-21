fruits = ["apple","banana","mango","banana"]

mixed=[10,"hello",3.5,True]
print(fruits[0])
print(fruits[2])
print(fruits[-2])
fruits[1]="kiwi"
print(fruits)

fruits.insert(1,"grappes")
fruits.append("orange")
print(fruits)

fruits.remove("apple")
print(fruits)

fruits.pop(2)
print(fruits)

#fruits.clear()
# print(fruits)

for item in fruits:
    print(item)

for i in range(len(fruits)):
    print(fruits[1])

length=len(fruits)
print(length)

count_list=fruits.count("apple")
print(count_list)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)