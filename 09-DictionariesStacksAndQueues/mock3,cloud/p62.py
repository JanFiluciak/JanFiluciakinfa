import os


def f(province):
    # dictionary: province name -> first letter of registration number
    letters = {}
    sciezka = os.path.join(os.path.dirname(__file__), "province.csv")
    with open(sciezka, encoding="utf-8", newline="") as file:
        for line in file:
            line_arr = line.strip().split(",")
            #print(letter_arr)
            letters[line_arr[1]] = line_arr[0]
        #print(letters)

    province_letter = letters[province]
    sciezka2 = os.path.join(os.path.dirname(__file__), "vehicle.txt")
    count = 0
    with open(sciezka2, encoding="utf-8") as file:
        for line in file:
            vehi = line.strip()
            if vehi[0] == province_letter:
                count += 1



    return count





if __name__ == "__main__":
    print(f("Małopolskie"))  # 11
    print(f("Mazowieckie"))  # 7
    print(f("Śląskie"))      # 6