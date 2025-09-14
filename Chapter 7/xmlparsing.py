import xml.dom.minidom

doc = xml.dom.minidom.parse("samplexmlL.xml")
#print(doc)

# print(doc.nodeName)
# print(doc.firstChild.tagName)

skills = doc.getElementsByTagName("skill")
print("Skill count:", skills.length)

for skill in skills:
    print(skill.getAttribute("name")) 

new_skill = doc.createElement("skill")
new_skill.setAttribute("name","jQuery")
doc.firstChild.appendChild(new_skill)

skills = doc.getElementsByTagName("skill")
print("Skill count:", skills.length)

for skill in skills:
    print(skill.getAttribute("name")) 