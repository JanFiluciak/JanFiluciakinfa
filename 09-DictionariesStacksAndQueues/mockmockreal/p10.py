#The file car_park.txt contains the number of parked cars for the subsequent days, one number per line. 
#Define a function f(n) that returns the largest total number of cars parked during n days that follow one another.

import os


def f(n):
    
    sciezka = os.path.join(os.path.dirname(__file__), "car_park.txt")
    with open(sciezka, "r") as file:
        text = file.read()
        cars = []
        text_fine = text.split()
        for number in text_fine:
            cars.append(int(number))
        max_cars = 0
        for number_cars in range(len(cars)-n+1):
            current_sum = sum(cars[number_cars:number_cars+n])
            if current_sum > max_cars:
                max_cars = current_sum
            
        



    return max_cars






if __name__ == "__main__":
    print(f(2))