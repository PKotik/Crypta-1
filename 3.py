import time

num1 = 9679021466765609713
num2 = 3857119397173568069

num3 = 885970682177647807087394808319187883013
num4 = 266454930443254261332355353442147734569

num5 = 40725696627773368004912890592846967298666712697731713786592659556762557236422089
num6 = 40027659623007905446788056610391701038149964763267432217910966950673451632367023


# table [i, ri, qi, xi, yi]
def ExTruEuclid(r1, r2):
    print("::Start::")
    
    r_prev, r_cur = max(r1, r2), min(r1, r2)
    x_prev, y_prev = 1, 0
    x_cur, y_cur = 0, 1
    i = 0
    
    print(f"{i}. ri = {r_prev}, qi = -, xi = {x_prev}, yi = {y_prev}")

    while r_cur != 0:
        i += 1
        
        q = round(r_prev / r_cur)
        r_next = r_prev - q * r_cur
        
        x_next = x_prev - q * x_cur
        y_next = y_prev - q * y_cur
        
        print(f"{i}. ri = {r_cur}, qi = {q}, xi = {x_cur}, yi = {y_cur}")
        
        r_prev, r_cur = r_cur, r_next
        x_prev, x_cur = x_cur, x_next
        y_prev, y_cur = y_cur, y_next

    nod = r_prev
    print(f"НОД: {nod} \nx: {x_prev} \ny: {y_prev}")
    print("::End::\n")
    print(((x_prev*num1) + (y_prev*num2)) == nod)

def ExTruEuclidTime(r1, r2):
    
    r_prev, r_cur = max(r1, r2), min(r1, r2)
    x_prev, y_prev = 1, 0
    x_cur, y_cur = 0, 1
    i = 0
    

    while r_cur != 0:
        i += 1
        
        q = round(r_prev / r_cur)
        r_next = r_prev - q * r_cur
        
        x_next = x_prev - q * x_cur
        y_next = y_prev - q * y_cur
        
        r_prev, r_cur = r_cur, r_next
        x_prev, x_cur = x_cur, x_next
        y_prev, y_cur = y_cur, y_next

    nod = r_prev

#ExTruEuclid(num1, num2)

total_time = 0
runs = 200

for _ in range(runs):
    start = time.time()
    ExTruEuclidTime(num1, num2)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time1: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExTruEuclidTime(num3, num4)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time2: {average_time_ms:.6f} мкс")

total_time = 0

for _ in range(runs):
    start = time.time()
    ExTruEuclidTime(num5, num6)
    end = time.time()
    total_time += (end - start)

average_time_ms = (total_time / runs) * 1000000
print(f"Time3: {average_time_ms:.6f} мкс")