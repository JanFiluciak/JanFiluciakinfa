def make_initials(s_full_name):
    #s_first_name = s_full_name[0]
    result = ""
    #print("pierwsza litera imienia to: ", s_first_name)
    for i in range(len(s_full_name)):
        if i==0 :#or s_full_name[i-1] == " " or i == len(s_full_name)-1:
            result += s_full_name[i] + "."
        if s_full_name[i] == " " and i + 1 < len(s_full_name):
            result += s_full_name[i+1] + "."
        if s_full_name[i] == " " and i + 1 < len(s_full_name):
            result += s_full_name[i-1] + "."
    return result
        
        
        
        
        #print(s_full_name[i])
        
            #return(f"{s_first_name}.{result}.")
            

print(make_initials("Jan Filuciak"))


