# JSON 
import json

contacts={"name": "vishwa","phone": "6547290744"}

with open("contacts.json","w") as f:
    json.dump(contacts,f,indent=4)

with open("contacts.json","r") as f:
    data = json.load(f)

print(data["name"])

# Json ex
import json

contact=[
    {"name":"vishwa","phone":"3782619038"},
    {"name":"mummy","phone":"2893291893"},
    {"name":"papa","phone":"9182738192"}
    ]

with open("contacts.json","w") as f:
    json.dump(contact,f,indent=4)

with open("contacts.json","r") as f:
    data = json.load(f)

for person in data:
    print(f"{person['name']} - {person['phone']}")



