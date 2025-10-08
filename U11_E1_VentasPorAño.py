import pandas as pd
ventas = {}
inicio = int(input("Introduce el año inicial: "))
fin = int(input("Introduce el año final: "))

for i in range(inicio, fin + 1):
    ventas.append(float(input(f"Introuce las ventas del año {i}:")))
ventas = pd.Series(ventas)
print(ventas)
print(ventas * 0.9)
