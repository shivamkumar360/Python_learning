
from student_rec_reader import select_top_student

def test_topselect():
    assert select_top_student([
        {'name': 'Aman', 'roll': 101, 'cgpa': 8.2, 'skills': ['C++', 'Python']},
        {'name': 'Riya', 'roll': 102, 'cgpa': 9.1, 'skills': ['Java', 'SQL']},
        {'name': 'Rahul', 'roll': 103, 'cgpa': 7.8, 'skills': ['Python', 'HTML']},
    ]) == {
        'name': 'Riya', 'roll': 102, 'cgpa': 9.1, 'skills': ['Java', 'SQL']
    }

    assert select_top_student([])==None
    assert select_top_student([{'name': 'Aman', 'roll': 101, 'cgpa': 8.2, 'skills': ['C++', 'Python']}])=={
        'name': 'Aman', 'roll': 101, 'cgpa': 8.2, 'skills': ['C++', 'Python']}