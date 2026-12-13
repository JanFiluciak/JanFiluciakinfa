#Define a function f(arr1, arr2) 
# that returns an array of the numbers from arr1 that do not appear in arr2, 
# in the order from arr1


def f(arr1,arr2):
    result = []
    for number in arr1:
        if number not in arr2:
            result.append(number)
    return result









if __name__ == "__main__":
    print(f([4, 36, 12, 28, 9, 44, 5], [5, 1, 36]))