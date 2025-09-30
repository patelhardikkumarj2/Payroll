def computepay(h, r):
    if h > 40:
        pay = (40 * r) + ((h-40) * r * 1.5)
    else:
        pay = (h * r)
    return pay

hrs = input("Enter Hours:")
k = float(hrs)
rte = input("Enter Rate:")
kk = float (rte)
p = computepay(k, kk)
print("Pay", p)