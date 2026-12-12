def f(array2D):
    for row_indeks in range(len(array2D)):
        for col_indeks in range(len(array2D[row_indeks])):
            if array2D[row_indeks][col_indeks] != array2D[col_indeks][row_indeks]:
                return False


    return True

if __name__ == "__main__":
    print(f([[1,2,3],[2,5,6],[3,6,9]]))
    print(f([[1,0],[2,1]]))