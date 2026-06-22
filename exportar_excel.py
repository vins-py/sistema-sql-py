import sqlite3
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment


ARCHIVO_BD = Path("ventas.db")
ARCHIVO_REPORTE = Path("reporte_sql.xlsx")


def conectar():
    return sqlite3.connect(ARCHIVO_BD)


def cargar_ventas():
    if not ARCHIVO_BD.exists():
        print("No existe ventas.db. Primero registra ventas con base_datos.py.")
        exit()

    conexion = conectar()

    try:
        ventas = pd.read_sql_query("SELECT * FROM ventas", conexion)
    except Exception as error:
        print("No se pudo leer la tabla ventas.")
        print(error)
        conexion.close()
        exit()

    conexion.close()

    if ventas.empty:
        print("No hay ventas registradas en la base de datos.")
        exit()

    return ventas


def preparar_datos(ventas):
    if "subtotal" not in ventas.columns:
        ventas["subtotal"] = ventas["cantidad"] * ventas["precio"]

    if "iva" not in ventas.columns:
        ventas["iva"] = ventas["subtotal"] * 0.16

    if "total" not in ventas.columns:
        ventas["total"] = ventas["subtotal"] + ventas["iva"]

    resumen = pd.DataFrame({
        "Dato": [
            "Total de ventas registradas",
            "Cantidad total vendida",
            "Subtotal general",
            "IVA general",
            "Total vendido"
        ],
        "Valor": [
            len(ventas),
            ventas["cantidad"].sum(),
            ventas["subtotal"].sum(),
            ventas["iva"].sum(),
            ventas["total"].sum()
        ]
    })

    ventas_por_producto = (
        ventas.groupby("producto", as_index=False)
        .agg({
            "cantidad": "sum",
            "subtotal": "sum",
            "iva": "sum",
            "total": "sum"
        })
        .sort_values("total", ascending=False)
    )

    ventas_por_dia = (
        ventas.groupby("fecha", as_index=False)
        .agg({
            "cantidad": "sum",
            "subtotal": "sum",
            "iva": "sum",
            "total": "sum"
        })
        .sort_values("fecha")
    )

    return resumen, ventas, ventas_por_producto, ventas_por_dia


def crear_excel(resumen, ventas, ventas_por_producto, ventas_por_dia):
    with pd.ExcelWriter(ARCHIVO_REPORTE, engine="openpyxl") as writer:
        resumen.to_excel(writer, sheet_name="Resumen", index=False)
        ventas.to_excel(writer, sheet_name="Ventas", index=False)
        ventas_por_producto.to_excel(writer, sheet_name="Ventas por producto", index=False)
        ventas_por_dia.to_excel(writer, sheet_name="Ventas por dia", index=False)


def dar_formato():
    libro = load_workbook(ARCHIVO_REPORTE)

    for hoja in libro.worksheets:
        hoja.freeze_panes = "A2"

        for celda in hoja[1]:
            celda.font = Font(bold=True)
            celda.alignment = Alignment(horizontal="center")

        for columna in hoja.columns:
            ancho_maximo = 0
            letra = columna[0].column_letter

            for celda in columna:
                if celda.value is not None:
                    ancho_maximo = max(ancho_maximo, len(str(celda.value)))

                encabezado = hoja.cell(row=1, column=celda.column).value

                if encabezado in ["precio", "subtotal", "iva", "total", "Valor"]:
                    if isinstance(celda.value, (int, float)):
                        celda.number_format = '$#,##0.00'

            hoja.column_dimensions[letra].width = ancho_maximo + 6

    libro.save(ARCHIVO_REPORTE)


def exportar_reporte():
    ventas = cargar_ventas()
    resumen, ventas, ventas_por_producto, ventas_por_dia = preparar_datos(ventas)

    crear_excel(resumen, ventas, ventas_por_producto, ventas_por_dia)
    dar_formato()

    print("Reporte creado correctamente.")
    print(f"Archivo generado: {ARCHIVO_REPORTE}")


exportar_reporte()
