#Define a function f(course, min_age, max_absences) that, for the students.json file, 
#returns the number of students of the given course who are at least min_age years old and have at most max_absences absences.
import json
import os
def f(course,min_age,max_absences):
    sciezka = os.path.join(os.path.dirname(__file__), "students1.json")
    count = 0
    with open(sciezka, "r") as file:
        students = json.load(file)

        for student in students["students"]:
            if student["age"]>min_age and student["absences"]<max_absences and student["course"] == course:
                count+=1




    return count










if __name__ == "__main__":
    print(f("statistics", 21, 4))
