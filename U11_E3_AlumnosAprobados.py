#Programa que recibe un diccionairo de calificaciones retorna una serie con los alumnos aprobados.
#Ordenados de menor a mayor
import pandas as pd

def alumnos_aprobados(notas):
    serie_notas = pd.Series(notas)
    aprobados = serie_notas[serie_notas > 6]
    return aprobados

def ordenar_aprobados(a):
    return a.sort_values()

notas = {"Andy" : 8, "Marcelo" : 10, "Joel" : 5, "Mario" : 4, "Ana" : 10, "Maria" : 8, "Mercedes" : 2}

print(ordenar_aprobados(alumnos_aprobados(notas)))