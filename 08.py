_calls_recursive = 0
_calls_memo = 0


def fibonacci_recursive(n):
    global _calls_recursive
    _calls_recursive += 1
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_memo(n, memo=None):
    global _calls_memo
    _calls_memo += 1
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def comparar(n):
    global _calls_recursive, _calls_memo

    _calls_recursive = 0
    resultado_rec = fibonacci_recursive(n)
    chamadas_rec = _calls_recursive

    _calls_memo = 0
    resultado_memo = fibonacci_memo(n)
    chamadas_memo = _calls_memo

    reducao = (1 - chamadas_memo / chamadas_rec) * 100

    print(f"n={n:2d} | resultado={resultado_rec:6d} | "
          f"sem memo: {chamadas_rec:6d} chamadas | "
          f"com memo: {chamadas_memo:3d} chamadas | "
          f"reducao: {reducao:.1f}%")


if __name__ == "__main__":
    print("Fibonacci: recursivo puro vs memoizacao\n")
    print(f"{'n':>4} | {'resultado':>9} | {'sem memo':>16} | {'com memo':>12} | {'reducao':>10}")
    print("-" * 70)
    for n in [5, 10, 15, 20, 25, 30]:
        comparar(n)
