def sumaNenteros(n):
    # caso Base
    if n == 1:
        return 1
    # llamada Recursiva
    else:
        return n + sumaNenteros(n - 1)

def main():
    print(sumaNenteros(6))  #imprime el resultado de la suma

if __name__ == "__main__":
    main()
