def mult(x, y):
    print(f"  chamando mult({x}, {y})")
    if y == 0:
        print(f"  caso base: mult({x}, 0) = 0")
        return 0
    resultado = x + mult(x, y - 1)
    print(f"  retorno: mult({x}, {y}) = {resultado}  [soma ocorre no retorno]")
    return resultado


if __name__ == "__main__":
    pares = [(3, 4), (5, 0), (7, 1), (2, 6)]
    for x, y in pares:
        print(f"\n--- mult({x}, {y}) ---")
        print(f"Resultado: {mult(x, y)}")
