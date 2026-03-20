import random
from dataclasses import dataclass


@dataclass
class Contadores:
    comparacoes: int = 0
    copias: int = 0

    def resetar(self):
        self.comparacoes = 0
        self.copias = 0


_c = Contadores()


def _particionar(arr, low, high):
    pivot = arr[high]
    _c.copias += 1
    i = low - 1
    for j in range(low, high):
        _c.comparacoes += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            _c.copias += 3
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    _c.copias += 3
    return i + 1


def _quicksort_inplace(arr, low, high):
    if low < high:
        pi = _particionar(arr, low, high)
        _quicksort_inplace(arr, low, pi - 1)
        _quicksort_inplace(arr, pi + 1, high)


def quicksort_medido(arr):
    data = arr[:]
    _c.resetar()
    _quicksort_inplace(data, 0, len(data) - 1)
    return data, _c.comparacoes, _c.copias


def _quickselect_inplace(arr, low, high, k):
    if low == high:
        return arr[low]
    pi = _particionar(arr, low, high)
    if k == pi:
        return arr[pi]
    if k < pi:
        return _quickselect_inplace(arr, low, pi - 1, k)
    return _quickselect_inplace(arr, pi + 1, high, k)


def quickselect_medido(arr, k):
    data = arr[:]
    _c.resetar()
    resultado = _quickselect_inplace(data, 0, len(data) - 1, k)
    return resultado, _c.comparacoes, _c.copias


def executar_comparacao(nome, arr):
    k = len(arr) // 2

    _, qs_comp, qs_cop = quicksort_medido(arr)
    elem, qsel_comp, qsel_cop = quickselect_medido(arr, k)

    print(f"\nCenario: {nome} (n={len(arr)}, k={k})")
    print(f"  {'algoritmo':12s} | {'comparacoes':>13} | {'copias':>8}")
    print(f"  {'-'*38}")
    print(f"  {'QuickSort':12s} | {qs_comp:>13} | {qs_cop:>8}")
    print(f"  {'QuickSelect':12s} | {qsel_comp:>13} | {qsel_cop:>8}")
    comp_ratio = qs_comp / qsel_comp if qsel_comp else float("inf")
    cop_ratio = qs_cop / qsel_cop if qsel_cop else float("inf")
    print(f"  QuickSort fez {comp_ratio:.1f}x mais comparacoes e {cop_ratio:.1f}x mais copias")
    print(f"  Elemento na posicao k={k}: {elem}")


if __name__ == "__main__":
    n = 30
    cenarios = {
        "ordenado":  list(range(1, n + 1)),
        "invertido": list(range(n, 0, -1)),
        "aleatorio": random.sample(range(1, n * 3), n),
    }

    print("=" * 55)
    print("Comparacao: QuickSort vs QuickSelect")
    print("=" * 55)

    for nome, arr in cenarios.items():
        executar_comparacao(nome, arr)

    print("\n" + "=" * 55)
    print("Conclusoes:")
    print("  - QuickSelect para quando encontra o indice alvo;")
    print("    QuickSort continua ordenando todo o array.")
    print("  - Para encontrar um unico elemento (ex: mediana),")
    print("    QuickSelect e significativamente mais eficiente.")
    print("  - Use QuickSort quando a ordenacao completa e necessaria.")
    print("  - Use QuickSelect quando so importa um elemento especifico.")
