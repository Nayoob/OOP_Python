import copy
import pprint as pp


person = {
    "name":"sufyan",
    "fatherName" : "Naseeb ullah",
    "contact_info":"03337132996",
    "blood_group": "O+",
     "education" : {
        'matric' : "Tameer-i-nau",
        'inter' : "Science College Quetta",
        'Bachlors' : "BUITEMS"
    },
    'skills' : ['python' , 'javascript' , 'java']    
}


personTwo = copy.deepcopy(person)

pp.pprint(person)
pp.pprint(personTwo)

person['skills'][0] = 'rust'

pp.pprint(person)
pp.pprint(personTwo)


print(person['education']['inter'])


for keys in person.keys():
    print(keys ,':' , person[keys])
