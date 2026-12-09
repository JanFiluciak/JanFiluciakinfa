def f(array):
    #print(array)
    for number in array:
        if array.count(number) == 1:
            return number


    






if __name__ == "__main__":
    print(f([2,2,3,3,4]))