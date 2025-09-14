import os
from os import path
#print(os.name)
import time
from datetime import datetime

# Check for item existence and type
""" print ("Item exists: ", path.exists("textfile.txt"))
print ("Item is a file: ", path.isfile("textfile.txt"))
print ("Item is a Directory: ", path.isdir("textfile.txt")) """

# Work with file paths 
# print("Path: ", path.realpath("textfile.txt"))
# print("Path and name: ", path.split(path.realpath("textfile.txt")))

# Get the modification time
t = time.ctime(path.getmtime("textfile.txt"))
# print(t)
# print(datetime.fromtimestamp(path.getmtime("textfile.txt")))

# Calculate how long ago the item was modified
td = datetime.now() - datetime.fromtimestamp(path.getmtime("textfile.txt"))
print(f"It has been {td} since the file was mosidied ")
print(f"Or , {td.total_seconds()} seconds ")

