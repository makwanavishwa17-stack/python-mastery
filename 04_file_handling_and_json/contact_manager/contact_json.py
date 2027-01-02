# json mini contact book

import json

# TO take data from old file
try:
    with open("contact.json","r") as f:
        contacts=json.load(f)
except FileNotFoundError:
    contacts=[]

# to add data
name=input("Enter name:")
contact=input("Enter Contact:")

contacts.append({"name":name,"contact":contact})

with open("contact.json","w") as f:
    json.dump(contacts,f,indent=4)

print("Saved!")

print("---Saved Contact Details---")
for person in contacts:
    print(f"{person['name']} - {person['contact']}")