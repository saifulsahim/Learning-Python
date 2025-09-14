def count_numbers(which, numbers):
   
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
        
    elif which !="odd" and which !="even":
       return -1
    
    print(count_numbers("ddffdf",[2,5,20,30,55]))

    #Solution 2 

#     def count_numbers(which, numbers):
#    if which !="odd" and which !="even":
#        return -1
       
#    count =0

#    if(which == "even"):
#         for x in numbers:
#           if (x % 2 == 0):    
#            count  = count + 1
#         return count

#    if(which == "odd"):
#         for x in numbers:
#           if (x % 2 == 1):    
#            count  = count + 1
#         return count

