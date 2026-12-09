import json
import os


def f(course, min_age, max_absences):
    #print(course, min_age, max_absences)
    sciezka = os.path.join(os.path.dirname(__file__), "students.json")
    count = 0
    #print(count)
    
    with open(sciezka, "r") as file:
        data = json.load(file) #sprawdzalem jak sie ten typ pliku ogarnia
        #print(data)

    
    for student in data["students"]: #to sprawdzalem jak zrobic
        if student["course"] == course and student["age"] >= min_age and student["absences"] <= max_absences:
            count += 1

    
    
    return count






if __name__ == "__main__":
    print(f("statistics", 21, 4))
    print(f("programming", 20, 6))