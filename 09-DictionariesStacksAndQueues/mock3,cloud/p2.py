def f(categories,expenses):
    most_expensive = ""
    max_sum = 0
    for i in range(len(categories)):
        sum = 0
        for week in expenses:
            sum += week[i]
        if sum > max_sum:
            max_sum = sum
            most_expensive = categories[i]
    
    
    
    
    
    
    return most_expensive






if __name__ == "__main__":
    print(f(["Food", "Transport", "Rent", "Entertainment"], [[120,40,250,30],[150,35,250,80],[110,45,250,20],[130,30,250,90]])) 
    print(f(["Food", "Transport", "Rent", "Entertainment"], [[50,10,0,100],[60,20,0,120]]))