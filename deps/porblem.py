""" import os
from os import path
# Folder path
folder_path = r"F:\python-workspace\deps"
# List all files & folders
items = os.listdir(folder_path )
        
def file_info():
 total_size = 0    
 for item in items:
    if item.endswith(".txt"):
        file_path = os.path.join(folder_path, item)
       
        if os.path.isfile(file_path):  # নিশ্চিত হও ফাইল কিনা
            file_size = os.path.getsize(file_path)
            total_size += file_size
    
 return total_size

print(file_info()) """



_expected_result = False
_hints = False

import os

def file_info():
    totalbytes = 0
    folder = r"F:\python-workspace\deps"   # raw string use
    # get a list of all the files in the current directory
    dirlist = os.listdir(folder)
    print(dirlist)
    exit()
    for entry in dirlist:
        # make sure it's a file and ends with .txt
        if os.path.isfile(folder + "/" + entry) and entry.endswith(".txt"):
            # add the file size to the total
            filesize = os.path.getsize(folder + "/" + entry)
            totalbytes += filesize
    return totalbytes

print(file_info())


