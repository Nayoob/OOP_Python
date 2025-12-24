from pprint import pprint

Donor = {
    "name":"sufyan",
    "fatherName" : "Naseeb ullah",
    "contact_info":"03337132996",
    "blood_group": "O+",
    "address":"nawakilli",
    "activestatus": True
}

Donor['name'] = 'jabbar'
print(Donor)
del Donor['address']

Donor['address'] = 'quetta'

print(Donor.get('address')) #if the value for corrosponding key doesnt exist it will give none
# print(Donor['address'])

def getContactInfo():  
    contact = Donor.popitem()
    return contact[1]

# print(getContactInfo())

# how to iterate on dictionaries in python 
# for key in Donor:
#     print(key , Donor[key])


# print(Donor)

for value in Donor.items():
    print(value[0])

# so these methods that we are using on dictoryies are returning view objects which are iterable 
# 
objec = Donor.keys()
objec2 = Donor.values()
objec3 = Donor.items()

print(objec)
Donor['status'] = 'Single'

print(objec)

# print(objec2)
# print(objec3)