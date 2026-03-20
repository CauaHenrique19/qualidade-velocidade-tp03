import random
from dataclasses import dataclass, field


@dataclass
class Contadores:
    comparacoes: int = 0
    copias: int = 0

    def resetar(self):
        self.comparacoes = 0
        self.copias = 0


_contadores = Contadores()


def _particionar(arr, low, high):
    pivot = arr[high]
    _contadores.copias += 1

    i = low - 1
    for j in range(low, high):
        _contadores.comparacoes += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            _contadores.copias += 3

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    _contadores.copias += 3

    return i + 1


def _quicksort(arr, low, high):
    if low < high:
        pi = _particionar(arr, low, high)
        _quicksort(arr, low, pi - 1)
        _quicksort(arr, pi + 1, high)


def quicksort_instrumentado(arr):
    data = arr[:]
    _contadores.resetar()
    _quicksort(data, 0, len(data) - 1)
    return data, _contadores.comparacoes, _contadores.copias


if __name__ == "__main__":
    tamanho = 20

    cenarios = {
        "ordenado":  list(range(1, tamanho + 1)),
        "invertido": list(range(tamanho, 0, -1)),
        "aleatorio": random.sample(range(1, tamanho * 5), tamanho),
    }

    print(f"{'Cenario':12s} | {'Comparacoes':>13} | {'Copias':>8}")
    print("-" * 40)
    for nome, arr in cenarios.items():
        _, comp, cop = quicksort_instrumentado(arr)
        print(f"{nome:12s} | {comp:>13} | {cop:>8}")

    print("\nDetalhamento (n=10, aleatorio):")
    arr_demo = random.sample(range(1, 51), 10)
    print(f"  entrada:  {arr_demo}")
    resultado, comp, cop = quicksort_instrumentado(arr_demo)
    print(f"  saida:    {resultado}")
    print(f"  comparacoes: {comp}")
    print(f"  copias:      {cop}")
