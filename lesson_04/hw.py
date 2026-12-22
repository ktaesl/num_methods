from math import sqrt , cos , sin

# Задача 2
a, b, da = 1 + 1e-8, 1.0, 1e-9
f = a - b
delta = (a + da - b) - f

print("#2")
print("cond по a =", abs(a / f))
print("cond по b =", abs(b / f))
print("f =", f, "delta_f =", delta, "delta_f/delta_a =", delta / da) 

# Задача 3
rows = []
for e in (1e-2, 1e-4, 1e-6):
    shift = e * e
    rows.append((e, shift, 1 - shift, 1 + shift))

def table(headers, rows):
    widths = [len(str(v)) for v in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(str(value)))
    print(" | ".join(str(v).ljust(widths[i]) for i, v in enumerate(headers)))
    print("-+-".join("-" * w for w in widths))
    for row in rows:
        print(" | ".join(str(v).ljust(widths[i]) for i, v in enumerate(row)))
print("#3")
table(("epsilon", "сдвиг", "корень 1", "корень 2"), rows)

#4
rows = []
for x in (1e100, 1e154, 1e155, 1e200, 1e300):
    naive = sqrt(x * x + x * x)
    stable = x * sqrt(2)
    rows.append((x, naive, stable))
print("#4") 
table(("a=b", "наивный sqrt(a*a+b*b)", "устойчивый"), rows)

#5
rows = []
for b in (1e8, 1e4, 1e12):
    d = sqrt(b * b - 4)
    bad = (-b + d) / 2
    good = 2 / (-b - d)
    ref = -2 / (b + d)
    rows.append((b, bad, good))
print("#5") 
table(("b", "плохой", "хороший", "ошибка плохого", "ошибка хорошего"), rows)

#7
def root_difference(x):
    bad = sqrt(x + 1) - sqrt(x)
    good = 1 / (sqrt(x + 1) + sqrt(x))
    ref = 1 / (sqrt(x + 1) + sqrt(x))
    return bad, good, ref

rows = []
for x in (1e4, 1e8, 1e12, 1e14, 1e16):
    bad, good, ref = root_difference(x)
    rows.append((x, bad, good, ref))
print("#7") 
table(("x", "плохой", "хороший", "эталон", "ошибка плохого", "ошибка хорошего"), rows)

#10
rows = []
for x in (1e-4, 1e-6, 1e-8, 1e-10):
    bad = (1 - cos(x)) / (x*x)
    good = 2*sin(x/2)**2/(x*x)
    ref = 0.5 - x*x/24 + x**4/720 - x**6/40320
    rows.append((x, "float32 без struct недоступен"))
print("#10")
table(("x", "float64-плохой", "float32", "float64-хороший"), rows)

#11
x = 1e16
a = sqrt(x+1)-sqrt(x)
b = sqrt(x)*(sqrt(1+1/x)-1)
reference = 1/(sqrt(x+1)+sqrt(x))
print("#11")
print("algorithm 1 =", a)
print("algorithm 2 =", b)
print("равны =", a == b)
print("эталонная рационализованная оценка =", reference)