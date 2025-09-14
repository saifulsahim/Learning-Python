def find_largest(numbers):
   total = ''
   for x in numbers:
     if(len(x) > len(total)):
        total = x
   return(len(total))    

print(find_largest([ "Hello World!",
    "And how can this be? For he is the Kwisatz Haderach!",
    "Four score and seven years ago",
    "Life moves pretty fast. If you don’t stop and look around once in a while, you could miss it."]))