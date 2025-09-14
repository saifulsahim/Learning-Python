# Open a file for writing and create it if it doesn't exist
""" 
sample_file = open("textfile.txt","w+")
sample_file.write("This is some sample text in our sample file")
sample_file.close()
 """

# Open the file for appending text to the end

sample_file = open("textfile.txt","a+")
sample_file.write("This is more some sample text in our sample file")
sample_file.write("This is even more some sample text in our sample file")
sample_file.close()
