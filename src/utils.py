def print_grid(spins):
    """スピン配置を ± で可視化"""
    for row in spins:
        print("".join("+" if s > 0 else "-" for s in row))
