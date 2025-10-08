#Programa que recibe un data frame y una lista de meses,
#y devuelva el balance de ventas de los meses en la lista
import pandas as pd


def balance_de_ventas(tabla : pd.DataFrame, meses : list) -> pd.DataFrame:
    balance_entero = tabla["Ventas"] - tabla["Gastos"]
    print(balance_entero.isin())
    balance_final = pd.DataFrame({"Balance" : balance_entero.loc[meses]})
    return balance_final
def inicio():
    meses = ["Enero", "Febrero", "Marzo", "Abril"]
    ventas = [30500, 35600, 28300, 33900]
    gastos = [22000, 23400, 18100, 20700]
    datos  = { "Ventas": ventas, "Gastos" : gastos }
    print(balance_de_ventas(pd.DataFrame(datos, meses), ["Enero", "Abril"]))

inicio()