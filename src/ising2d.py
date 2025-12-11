import random


def initial_spins(L):
    """L×L 格子のランダム初期状態 (+1/-1)"""
    return [[random.choice([-1, 1]) for _ in range(L)] for _ in range(L)]


def energy(spins, J=1.0):
    """2D イジングのエネルギー"""
    L = len(spins)
    E = 0.0
    for i in range(L):
        for j in range(L):
            s = spins[i][j]
            # 近接（上下左右）
            E += -J * s * spins[(i + 1) % L][j]
            E += -J * s * spins[i][(j + 1) % L]
    return E


def magnetization(spins):
    L = len(spins)
    total = sum(spins[i][j] for i in range(L) for j in range(L))
    return total / (L * L)
