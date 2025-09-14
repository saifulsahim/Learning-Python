# print("Hey Say my name")
# name = input("what is your name? ")
# print("Nice to meet you", name)

myint = 10
myfloat = 13.2576
mystr = "This is a string"
mybool = True

# We can display the content of a vari
#print(myint)
#print(mystr)

# Operators are used to perform operat
# print(myint + myfloat)
# print(myint * myfloat)
# print(myint / myfloat)
# print(myint % 3)

# mylist = [0,1,"two",3.2,False,5.6]
# print(len(mylist));

#Set
# this = {1,1,2,2,3,4}
# print(this)

#Dictionary
myDict = {
    "one" : 1 ,
    "two" : 2,
    3 : "three",
    4.5 : ["four", "point", "fice"]
}
#print(myDict[4.5])
myDict["seven"] = 7
#print("onee" in myDict)
#print(myDict.keys())
#print(myDict.values())

# for key,val in myDict.items():
#     print(key,val)

x,y = 15,10
# print(x,y)

# if(x >y):
#  print("x is greater than y")
# elif x == y:
#  print("x is same as y")
# else: 
#  print("x is less than y")

# result = "x is less than y" if(x < y) else " x greater or equal to y"
# print(result)


# While Loop
# answer = input("Should I stop?")
# while answer != "yes":
#     print(answer)
#     answer = input("Should I ghjjj?")

days = ["mon","Tue","Wed","Thu"]
# for d in days:
#  if(d == "Tue"):
#     continue
#  print(d)
# for i,d in enumerate(days):
#     print(i,d)


# def func_heelo(greeting):
#     print("heelo Miqdad")
#     name = input("who are you")
#     print(greeting, name)

# func_heelo("How you doing")    

# def multi_add(*args):
#     result = 0
#     for x in args:
#         result = result+x
#     return result
    
# print(multi_add(4,5,10,4))


""" def count_numbers(which, numbers):
   
    count =0

    if(which == "even"):
        for x in numbers:
          if (x % 2 == 0):    
           count  = count + 1
        return count
    elif which == "odd":
        for x in numbers:
          if (x % 2 == 1):    
           count  = count + 1
        return count
    elif which !="odd" or which !="even" :
       return -1
       

print(count_numbers("ddffdf",[2,5,20,30,55]))
 """

mystring = "The quick, brown fox jumped over the lazy dog!"
mynumbers = [1,3,5,6,9,12,14,17,20,30]

""" print(max(mystring))
print(max(mynumbers)) """

# the str() function will return a string version of an object
prefix = "result: "
result = 5
#print(prefix + str(result))

# range(start, stop, step) will create a range of numbers 
# You can use ranges along with loops
""" for i in range(5,15,3):
    print(i) """
for i in range(5,len(mystring),2):
    print(mystring[i])

# the print function itself is pretty flexible - you can embed variables directly in it
""" greeting = "Hello!"
count = 10
print(f"{greeting} you are visitor number {count}") """
