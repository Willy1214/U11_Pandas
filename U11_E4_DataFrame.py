#Programa que muestra el siguiente data frame:
"""Mes	Ventas	Gastos
Enero	30500	22000
Febrero	35600	23400
Marzo	28300	18100
Abril	33900	20700"""
import pandas as pd
meses = ["Enero", "Febrero", "Marzo", "Abril"]
ventas = [30500, 35600, 28300, 33900]
gastos = [22000, 23400, 18100, 20700]
datos  = {"Meses" : meses, "Ventas": ventas, "Gastos" : gastos }
dataFrame = pd.DataFrame(datos)
print(dataFrame)