def f(subject):
    best = ''
    highest = 0
    for name, score in subject.items():
        average = sum(score)/len(score)
        if average>highest:
            highest = average
            best = name

    return best

if __name__ == "__main__":
    grades = {
        "matma" : [3,4,5],
        "historia": [5,3,2],
        "polski": [2,6,6]
    }
    print(f(grades))
