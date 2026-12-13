import os
import json

def f(age):
    result = []
    sciezka = os.path.join(os.path.dirname(__file__), "dogs.json")
    with open(sciezka, "r") as file:
        text = file.read()

        dog_names = json.loads(text)
        
        for dog in dog_names:
            #print(name)
            if dog["age"]<age:
                result.append(dog["name"])
            
    return result




















if __name__ == "__main__":
    print(f(5))