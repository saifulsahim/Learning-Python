import urllib.request
import json


web_url = urllib.request.urlopen("http://uselessfacts.jsph.pl/api/v2/facts/random")
#print("Result code : ", web_url.getcode())

data = web_url.read()
print(data)

theJSON = json.loads(data)
print(theJSON["text"])