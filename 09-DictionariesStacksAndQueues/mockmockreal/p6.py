#The file reservations.json contains a dictionary with the key "reservations" and an array of hotel reservations. 
#The value of a reservation is the number of nights multiplied by the price per night.
#Define a function f(paid) that returns the total value of the paid reservations (paid = True) or the unpaid reservations (paid = False).

import json
import os

def f(paid):
    value = 0
    total_value = 0
    sciezka = os.path.join(os.path.dirname(__file__), "reservations.json")
    with open(sciezka, "r") as file:
        text = file.read()
        reservations_json = json.loads(text)
        for reservation in reservations_json["reservations"]:
            if reservation["paid"] == paid:
                value = reservation["price_per_night"]*reservation["nights"]
                total_value += value






    return total_value





if __name__ == "__main__":
    print(f(False))