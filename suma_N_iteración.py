n = 6        # límite de iteraciones
print(f"Sumando los números del 1 al {n}")
suma = 0    #inicialización

#el ciclo
for contador in range(1, n + 1):
    suma += contador  # la suma acumulada

print(f"La suma es: {suma}")