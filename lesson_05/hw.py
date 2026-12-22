import numpy as np

rng = np.random.default_rng(42)

raw = rng.normal(20, 2, size=(30, 4))

raw[7, 2] = 100

print("Исходные данные:")
print(raw)

print("Shape:", raw.shape)
print("Dtype:", raw.dtype)
print("Size:", raw.size)

mean = raw.mean(axis=0)
std = raw.std(axis=0)

mask = np.abs(raw - mean) > 3 * std

print("Количество выбросов:", np.sum(mask))

raw_nan = raw.copy()
raw_nan[mask] = np.nan

print("Данные с nan:")
print(raw_nan)

column_mean = np.nanmean(raw_nan, axis=0)

raw_clean = np.where(np.isnan(raw_nan), column_mean, raw_nan)

print("Данные после замены:")
print(raw_clean)

transposed = raw_clean.T

print("Форма после транспонирования:")
print(transposed.shape)

back = transposed.T

print("Данные не изменились:")
print(np.array_equal(raw_clean, back))

flat = raw_clean.ravel()

print("Форма после ravel:")
print(flat.shape)

restored = flat.reshape(30, 4)

print("Данные восстановлены:")
print(np.array_equal(raw_clean, restored))

mean = raw_clean.mean(axis=0)
std = raw_clean.std(axis=0)

print("Среднее:")
print(mean)

print("Стандартное отклонение:")
print(std)
normalized = (raw_clean - mean) / std

print("Нормированные данные:")
print(normalized)

print("Среднее после нормировки:")
print(normalized.mean(axis=0))

print("Стандартное отклонение после нормировки:")
print(normalized.std(axis=0))