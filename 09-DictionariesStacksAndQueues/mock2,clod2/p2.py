#An array contains integers. 
# Every number appears in the array exactly twice, except one number, which appears only once. 
# Define a function f(arr) that returns the number that appears only once.
def f(arr):
    #print(arr)
    result = 0
    for number in arr:
        if arr.count(number) == 1:
            result  = number


    return result







if __name__ == "__main__":
    print(f([4, 9, 2, 9, 4]))