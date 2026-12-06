def f(array):
    allowed = "qwertyuiopasdfghjklzxcvbnm"
    numbers = "1234567890_"
    allowed_all = allowed + allowed.upper() + numbers
    #print(allowed_all)
    count = 0


    for username in array:
        if len(username) < 4 or len(username) > 12:
            continue
        ok = True
        for c in username:
             if c not in allowed_all:
                ok = False
                break
        if ok:
            #print(username)
            count += 1




    return count






if __name__ == "__main__":
    print(f(["uekaaa","water_7x","anna.may","a_b_cdef"])) 