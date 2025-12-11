import random
import math


def metropolis_step(spins, beta, J=1.0):
    """2D メトロポリス 1 ステップ"""
    L = len(spins)
    i = random.randrange(L)
    j = random.randrange(L)

    s = spins[i][j]

    # 近接4方向
    neighbors = (
        spins[(i + 1) % L][j]
        + spins[(i - 1) % L][j]
        + spins[i][(j + 1) % L]
        + spins[i][(j - 1) % L]
    )

    dE = 2 * J * s * neighbors

    if dE <= 0:
        spins[i][j] = -s
    else:
        if random.random() < math.exp(-beta * dE):
            spins[i][j] = -s
