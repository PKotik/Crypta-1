import time

num1 = 9679021466765609713
num2 = 3857119397173568069

num3 = 885970682177647807087394808319187883013
num4 = 266454930443254261332355353442147734569

num5 = 40725696627773368004912890592846967298666712697731713786592659556762557236422089
num6 = 40027659623007905446788056610391701038149964763267432217910966950673451632367023

# table [i, ri, qi, xi, yi]
def ExEuclid(num1, num2):
    print ("::Start::")
    calc = []
    str1 = [0,num1,0,1,0]
    str2 = [1,num2,num1//num2,0,1]
    i = 0
    calc.append(str1)
    print(f"{i}. ri : {calc[i][1]} | qi : {calc[i][2]} | xi : {calc[i][3]} | yi : {calc[i][4]}")
    calc.append(str2)
    i = 1
    print(f"{i}. ri : {calc[i][1]} | qi : {calc[i][2]} | xi : {calc[i][3]} | yi : {calc[i][4]}")
    i = 2
    mod = calc[i-2][1]%calc[i-1][1]
    str2 = [i, mod, calc[i-1][1]//mod, calc[i-2][3]-(calc[i-1][3]*calc[i-1][2]), calc[i-2][4]-(calc[i-1][4]*calc[i-1][2])]
    calc.append(str2)
    while calc[i][1] != 0:
        print(f"{i}. ri : {calc[i][1]} | qi : {calc[i][2]} | xi : {calc[i][3]} | yi : {calc[i][4]}")
        i+=1
        mod = calc[i-2][1]%calc[i-1][1]
        if mod == 0:
            break
        stri = [i,mod, calc[i-1][1]//mod, calc[i-2][3]-(calc[i-1][3]*calc[i-1][2]), calc[i-2][4]-(calc[i-1][4]*calc[i-1][2])]
        calc.append(stri)
    print(f"НОД: {calc[i-1][1]} xi : {calc[i-1][3]} yi : {calc[i-1][4]}")
    print ("::End::")


def ExEuclidTime(num1, num2):
    calc = []
    str1 = [0,num1,0,1,0]
    str2 = [1,num2,num1//num2,0,1]
    i = 0
    calc.append(str1)
    calc.append(str2)
    i = 1
    i = 2
    mod = calc[i-2][1]%calc[i-1][1]
    str2 = [i, mod, calc[i-1][1]//mod, calc[i-2][3]-(calc[i-1][3]*calc[i-1][2]), calc[i-2][4]-(calc[i-1][4]*calc[i-1][2])]
    calc.append(str2)
    while calc[i][1] != 0:
        i+=1
        mod = calc[i-2][1]%calc[i-1][1]
        if mod == 0:
            break
        stri = [i,mod, calc[i-1][1]//mod, calc[i-2][3]-(calc[i-1][3]*calc[i-1][2]), calc[i-2][4]-(calc[i-1][4]*calc[i-1][2])]
        calc.append(stri)

#ExEuclid(num1, num2)

total_time = 0
runs = 200

for _ in range(runs):
    start = time.time()
    ExEuclidTime(num1, num2)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time1: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExEuclidTime(num3, num4)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time2: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExEuclidTime(num5, num6)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time3: {average_time_ms:.6f} мкс")