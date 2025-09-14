# Solution 1
""" def is_palindrome(s):
   checker = ''
   for t in s:
       if t.isalnum(): 
        checker  = checker + t.lower()
        #print(checker)
   return checker == checker[::-1]

print(is_palindrome("Madam, I'm Adam.")) """


""" def is_palindrome(s):
   checker = ''
   for t in s:
       if t.isalnum(): 
        checker  = checker + t.lower()
      
   reverseStr = ""
   Strindex = len(checker)-1

   while(Strindex >=0):
      reverseStr = reverseStr + checker[Strindex]
      print(checker[Strindex])
      Strindex = Strindex -1

   if(checker == reverseStr):
      return True
   return False     
print(is_palindrome("Radar")) """

def is_palindrome(s):
  emptyStr = ''
  for t in s :
    if t.isalnum(): 
      emptyStr = emptyStr + t.lower()

  reverseStr = ''
  Strlen = len(emptyStr)-1
  while(Strlen >= 0):
    reverseStr = reverseStr + emptyStr[Strlen]
    Strlen = Strlen - 1

  if(emptyStr == reverseStr):
     return True
  return False 
    
    
print(is_palindrome("Radar"))