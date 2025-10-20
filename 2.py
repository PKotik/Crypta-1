import time

num1 = 9679021466765609713
num2 = 3857119397173568069

num3 = 885970682177647807087394808319187883013
num4 = 266454930443254261332355353442147734569

num5 = 40725696627773368004912890592846967298666712697731713786592659556762557236422089
num6 = 40027659623007905446788056610391701038149964763267432217910966950673451632367023

def div(c, p, q, a, b):
    if p & 1 or q & 1:
        return (c >> 1, (p + b) >> 1, (q - a) >> 1)
    else:
        return (c >> 1, p >> 1, q >> 1)

# table [i, ri, qi, xi, yi]
def ExBinEuclid(r1, r2):
    print("::Start::")

    x1, y1 = 1, 0
    x2, y2 = 0, 1
    i = 0
    k = 0
    while not (r1 & 1 or r2 & 1):
        r1 >>= 1
        r2 >>= 1
        k += 1

    a_const, b_const = r1, r2
    while not r1 & 1:
        r1, x1, y1 = div(r1, x1, y1, a_const, b_const)

    print(f"{i}. ri : {r1} | qi : - | xi : {x1} | yi : {y1}")

    while r1 != r2:
        if not r2 & 1:
            r2, x2, y2 = div(r2, x2, y2, a_const, b_const)
        elif r2 < r1:
            r1, r2 = r2, r1
            x1, x2 = x2, x1
            y1, y2 = y2, y1
        else:
            r2 = r2 - r1
            x2 = x2 - x1
            y2 = y2 - y1
        i += 1
        print(f"{i}. ri : {r2} | qi : - | xi: {x2} | yi: {y2}")

    nod = r1 << k
    print(f"НОД: {nod} \nx: {x2} \ny: {y2}")
    print("::End::")

    print(((x2*num1) + (y2*num2)) == nod)

def ExBinEuclidTime(r1, r2):
    x1, y1 = 1, 0
    x2, y2 = 0, 1
    i = 0
    k = 0
    while not (r1 & 1 or r2 & 1):
        r1 >>= 1
        r2 >>= 1
        k += 1

    a_const, b_const = r1, r2
    while not r1 & 1:
        r1, x1, y1 = div(r1, x1, y1, a_const, b_const)

    while r1 != r2:
        if not r2 & 1:
            r2, x2, y2 = div(r2, x2, y2, a_const, b_const)
        elif r2 < r1:
            r1, r2 = r2, r1
            x1, x2 = x2, x1
            y1, y2 = y2, y1
        else:
            r2 = r2 - r1
            x2 = x2 - x1
            y2 = y2 - y1
        i += 1
    nod = r1 << k

#ExBinEuclid(num1, num2)

total_time = 0
runs = 200

for _ in range(runs):
    start = time.time()
    ExBinEuclidTime(num1, num2)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time1: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExBinEuclidTime(num3, num4)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time2: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExBinEuclidTime(num5, num6)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time3: {average_time_ms:.6f} мкс")