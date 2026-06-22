# Sistema de Ventas con SQLite y Python

Este proyecto usa Python y SQLite para registrar ventas en una base de datos local.

El sistema permite registrar ventas, consultar ventas guardadas, ver resumen general, agrupar ventas por producto, agrupar ventas por día, eliminar ventas y exportar la información a un reporte Excel.

## Funciones principales

- Crea una base de datos SQLite.
- Registra ventas desde un menú en terminal.
- Guarda fecha, hora, producto, cantidad, precio, subtotal, IVA y total.
- Consulta ventas registradas.
- Muestra resumen general.
- Agrupa ventas por producto.
- Agrupa ventas por día.
- Permite eliminar ventas por ID.
- Exporta la base de datos a Excel.

## Archivos principales

- `base_datos.py`: sistema principal con menú.
- `exportar_excel.py`: genera un reporte Excel desde la base de datos.
- `ventas.db`: base de datos SQLite.
- `reporte_sql.xlsx`: reporte generado desde la base de datos.

## Tecnologías usadas

- Python
- SQLite
- Pandas
- OpenPyXL
- Excel

## Objetivo del proyecto

Este proyecto fue creado para practicar bases de datos con Python usando SQLite, aprendiendo operaciones básicas como insertar, consultar, agrupar, eliminar datos y exportar resultados a Excel.