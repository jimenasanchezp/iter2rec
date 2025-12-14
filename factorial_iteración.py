def factorial_iterativo(n: int) -> int:    
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

def main():
    print("Ingrese un número entero no negativo: ")
    n = int(input())
    try:
        print(f"El factorial de {n} es {factorial_iterativo(n)}")
    except ValueError as e:
        print(e)
if __name__ == "__main__":
    main()