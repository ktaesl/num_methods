import numpy as np
import matplotlib.pyplot as plt
from math import det, cond
def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.
    Возвращает: (x, journal, status)
    x — найденное приближение
    journal — список записей {iter, residual, step}
    status —
    'ok' | 'max
    _
    iter' | 'diverged'
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):raise ValueError("На диагонали есть нули — метод Якоби неприменим")
    journal = []
    prev_residual = None
    for k in range(1, max_iter + 1):
    # ── Итерация Якоби ──────────────────────────────────
        x_new = (b - A @ x + diag * x) / diag
    # ── Контрольные величины ────────────────────────────
    residual = np.linalg.norm(A @ x_new - b)
    step = np.linalg.norm(x_new - x)
    journal.append({
    "iter": k,
    "residual": residual,
    "step": step,
    })
    if verbose:
        print(f"iter {k:3d}: residual = {residual:.3e},"f"step = {step:.3e}")

A = np.array([ 1, 2],
             [3, 4])
b = np.array([5, 11])
x = A / b

ans_a = det(A)
ans_b = det(np.linalg.inv(A))
ans_c = cond(A)

# Вывод: решение устойчиво, так как определитель не равен нулю и матрица невырожденная, то есть решение существует и единственно.