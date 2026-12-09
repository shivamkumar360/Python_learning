import json

try:

    with open("student_rec.json","r") as f:
        student_dict=json.load(f)

except FileNotFoundError:
    print("Student file not found.")
    exit()

except json.JSONDecodeError:
    print("Invalid JSON format.")
    exit()

def select_top_student(students):
    if students:
        top_student = max(students, key=lambda st: st["cgpa"])
        return top_student
    else:
        return None



for st in student_dict:
    print(f"{st["name"]}:{st["cgpa"]}")

top_st=select_top_student(student_dict)
print(f"{top_st["name"]} has higest cgpa {top_st["cgpa"]}")


for st in student_dict:
    if "Git" not in st["skills"]:
        st["skills"].append("Git")

with open("student_rec.json","w") as f:
    json.dump(student_dict,f,indent=4)

