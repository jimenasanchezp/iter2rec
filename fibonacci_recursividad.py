def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        # La función se llama a sí misma dos veces
        return fibonacci(n - 1) + fibonacci(n - 2)
    
def main(): 
    print("Ingrese un número entero no negativo: ")
    n = int(input())
    if n < 0:
        print("El número no debe ser negativo.")
    else:
        print(f"El término {n} de la secuencia de Fibonacci es {fibonacci(n)}")

if __name__ == "__main__":
    main()
