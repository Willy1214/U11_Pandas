import pandas as pd
# Programa que recibe un diccionario de calificaciones e imprima una serie con la nota mínima, la máxima, media y la desviación típica
def estadisticas_notas(n):
    notas = pd.Series(n)
    estadisticas = pd.Series([notas.min(), notas.max(), notas.mean(), notas.std()], index = ["Minimo", "Maximo", "Media", "Desviacion"])
    return estadisticas
notas = {"Pedro" : 5, "Alan" : 6, "Lucia" : 8, "Julia" : 9}


print(estadisticas_notas(notas))

