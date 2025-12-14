def fibonacci(n):
    # Casos base: si es 0 o 1, retornamos n
    if n == 0 or n == 1:
        return n
    
    fibinf = 0
    fibsup = 1
    
    # El bucle for en Python usa 'range'.
    # range(2, n + 1) significa: desde 2 hasta n (incluido)
    for i in range(2, n + 1):
        x = fibinf        # Guardamos el valor viejo
        fibinf = fibsup   # Avanzamos el inferior
        fibsup = x + fibinf # Calculamos el nuevo superior
        
    return fibsup

def main(): 
    print("Ingrese un número entero no negativo: ")
    n = int(input())
    if n < 0:
        print("El número no debe ser negativo.")
    else:
        print(f"El término {n} de la secuencia de Fibonacci es {fibonacci(n)}")

if __name__ == "__main__":
    main()