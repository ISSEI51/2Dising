from ising2d import initial_spins, energy, magnetization
from metropolis2d import metropolis_step
from schedule import linear_schedule
from utils import print_grid


def run_simulation():
    L = 20  # 格子サイズ
    J = 1.0
    steps = 5000

    T_start = 3.5  # 相転移温度 Tc ≈ 2.269 より上
    T_end = 0.5

    spins = initial_spins(L)

    print("=== 2D Ising Model Simulation (Metropolis + SA) ===")
    print(f"L={L}, steps={steps}")

    for t in range(steps):
        T = linear_schedule(t, steps, T_start, T_end)
        beta = 1.0 / T

        # 1 MCS (L×L 回更新)
        for _ in range(L * L):
            metropolis_step(spins, beta, J)

        # ログ
        if t % 500 == 0:
            m = magnetization(spins)
            E = energy(spins)
            print(f"step={t:4d}, T={T:.3f}, E={E:.2f}, m={m:.2f}")

    print("\n=== Final State ===")
    print_grid(spins)
    print("Energy:", energy(spins))
    print("Magnetization:", magnetization(spins))


if __name__ == "__main__":
    run_simulation()
