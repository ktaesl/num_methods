# Задача 14
import math

x = 1.0
n = 10_000
thresholds = [1e-9, 1e-6, 1e-3]
crossings = {t: None for t in thresholds}
reference = math.exp(n * math.log(1.0001))

for i in range(1, n + 1):
    x *= 1.0001
    reference = math.exp(i * math.log(1.0001))
    delta = abs(x - reference) / abs(reference)

    for t in thresholds:
        if crossings[t] is None:
                print(f"Порог {t:.0e} не превышен")
        elif crossings[t] is None and delta > t:
            crossings[t] = i
        else:
            print(f"Порог {t:.0e} превышен на шаге {crossings[t]}")


print(f"Количество итераций: {n}")
print(f"Полученное значение: {x:.15f}")
print(f"Эталонное значение:  {reference:.15f}")
print(f"Относительная погрешность: {abs(x - reference) / abs(reference):.15e}")

