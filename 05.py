def teams(candidates, k):
    if k == 0:
        return [""]
    if len(candidates) < k:
        return []

    first = candidates[0]
    rest = candidates[1:]

    with_first = [
        f"{first},{combo}" if combo else first
        for combo in teams(rest, k - 1)
    ]
    without_first = teams(rest, k)

    return with_first + without_first


if __name__ == "__main__":
    jogadores = ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"]

    for k in range(1, len(jogadores) + 1):
        combos = teams(jogadores, k)
        print(f"\nTimes de {k} jogador(es): {len(combos)} combinacao(oes)")
        for c in combos:
            print(f"  {c}")
