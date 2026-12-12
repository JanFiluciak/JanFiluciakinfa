temperatures = [3, 7, 1, -2, 6, -4, 5, 1, 2, 3,
 4, -1, 0, 2, -1, -2, 5, -2, 7, 2,
 1, 4, 1, -4, 2, 3, 6, 7, 5, 7]

measurment = len(temperatures)

temp_total = 0
for temp in temperatures:
    temp_total += temp
avg_temp = temp_total / measurment

min_temp = min(temperatures)
max_temp = max(temperatures)

negativ_temp = 0
i = 0
while i < measurment:
    if temperatures[i] < 0:
        negativ_temp += 1
    i += 1

print(measurment)
print(round(avg_temp, 2))
print(max_temp)
print(min_temp)
print(negativ_temp)