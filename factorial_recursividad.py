def factorial_recursivo(n: int) -> int:
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n in (0, 1):
        return 1
    return n * factorial_recursivo(n - 1)

def main():
    print("Ingrese un número entero no negativo: ")
    n = int(input())
    try:
        print(f"El factorial de {n} es {factorial_recursivo(n)}")
    except ValueError as e:
        print(e)
if __name__ == "__main__":
    main()