#A two-dimensional array contains the same number of rows and columns. 
# Define a function f(array2D) that returns True if the sum of the values on the main diagonal (top-left to bottom-right) is equal to the sum of the values on the other diagonal (top-right to bottom-left), 
# and False otherwise.
def f(array):
    diagonal_sum = 0
    reverse_diagonal_sum = 0
    result = False

    for row_indeks in range(len(array)):
        diagonal_sum += array[row_indeks][row_indeks]
        reverse_diagonal_sum += array[row_indeks][len(array)-row_indeks-1]
        
            
    if diagonal_sum == reverse_diagonal_sum:
        result = True

    return result


if __name__ == "__main__":
    print(f([[1,2,3],[4,5,6],[7,8,9]]))
    print(f([[2,0,1],[3,4,5],[1,1,9]]))