import json

try:
    with open("studnt.json", "r") as f:
        python_data = json.load(f)

except FileNotFoundError:
    print("student.json does not exist!")
    exit()

for i in python_data:
    if(i!="skills"):
        print(f"{i}:{python_data[i]}")
    else:
        print("Skills:")
        for skill in python_data["skills"]:
            print(skill)


python_data["cgpa"]=9.5
python_data['skills'].append("FastApi")

with open("student.json","w") as f:
    json.dump(python_data,f,indent=4)


