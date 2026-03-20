def knapsack(target, weights, index=0):
    if target == 0:
        return [[]]
    if target < 0 or index >= len(weights):
        return []

    weight = weights[index]

    with_current = [
        [weight] + combo
        for combo in knapsack(target - weight, weights, index + 1)
    ]
    without_current = knapsack(target, weights, index + 1)

    return with_current + without_current


if __name__ == "__main__":
    cenarios = [
        (10, [2, 3, 5, 7, 8]),
        (6, [1, 2, 3, 4, 5]),
        (15, [3, 5, 7, 9, 11]),
        (4, [1, 2, 3]),
    ]

    for target, weights in cenarios:
        combos = knapsack(target, weights)
        print(f"\nalvo={target}, pesos={weights}")
        if combos:
            for c in combos:
                print(f"  {c} -> soma={sum(c)}")
        else:
            print("  Nenhuma combinacao encontrada.")
