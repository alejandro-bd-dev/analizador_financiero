import pandas as pd
import csv
from datetime import datetime, timedelta

def cargar_datos():
    df = pd.read_csv("datos.csv")
    return df

def registrar_ingreso(tipo, categoria, fecha, monto, descripcion):
    registro = {
        "tipo" : tipo,
        "categoria" : categoria, 
        "fecha" : fecha,
        "monto" : monto,
        "descripcion" : descripcion
    }

    with open(
        "datos.csv",
        "a"
    ) as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=["tipo", "categoria", "fecha", "monto", "descripcion"]
        )
        writer.writerow(registro)

def calcular_estadistica(tipo, periodo):
    df = cargar_datos()
    df = filtrar_periodo(df, periodo )
    filtrado = df[df["tipo"] == tipo]
    monto = filtrado["monto"]
    suma = monto.sum()
    promedio =monto.mean()
    return {"suma" : suma, "promedio" : promedio}

def filtrar_periodo(df, periodo):    
    df["fecha"] = pd.to_datetime(
        df["fecha"],
        dayfirst = True)    
    dias = {
        "semanal" : 7,
        "mensual" : 30,
        "trimestral" : 90,
        "anual" : 365
    }
    presente = datetime.now()
    limite = (presente - timedelta(days = dias[periodo]))
    resultado = df[df["fecha"] >= limite]
    return resultado
    
def balance(periodo):
    ingresos = calcular_estadistica("ingreso", periodo) 
    gastos = calcular_estadistica("gasto", periodo)
    total_ingresos = ingresos["suma"]
    promedio_ingresos = ingresos["promedio"]
    total_gastos = gastos["suma"]
    promedio_gastos = gastos["promedio"]
    total = total_ingresos - total_gastos
    total_promedio = promedio_ingresos - promedio_gastos
    return {"total" : total, "total_promedio" : total_promedio}