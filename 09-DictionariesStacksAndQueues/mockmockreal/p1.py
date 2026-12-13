#An array contains a student's test results: 
#True means a correct answer and False an incorrect answer. 
#Tests may have different numbers of questions. 
#Define a function f(results1, results2) that returns True if the first student has the same or a higher percentage of correct answers than the second student,
#and False otherwise. Based on: 07 – test results statistics.
def f(results1,results2):
    #print(results1,results2)
    result = False
    points1 = results1.count(True)/len(results1)
    points2 = results2.count(True)/len(results2)
    #print(points1)

    if points1>=points2:
        result = True
    else:
        result = False

    return result






if __name__ == "__main__":
    print(f([True, False, True], [True, True, False, True]))
    print(f([True, True], [False, True, True]))