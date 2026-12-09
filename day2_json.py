#    What is JSON?
#    JSON stands for JavaScript Object Notation.
#    JSON is a language-independent format used to store and exchange data between different applications.

import json

student={"name":"Shivam", "semester":6,"cgpa":9}
json_data=json.dumps(student,indent=4)   #python dict to json string
print(json_data)
print(type(json_data))                   #string
python_data = json.loads(json_data)      #json string to python dict
python_data["cgpa"]=10
print(python_data)
print(type(python_data))                 #dict