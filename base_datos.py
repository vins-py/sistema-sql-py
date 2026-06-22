import sqlite3
from pathlib import Path
from datetime import datetime


ARCHIVO_BD = Path("ventas.db")


def conectar():
    conexion = sqlite3.connect(ARCHIVO_BD)
    return conexion


def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            producto TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            subtotal REAL NOT NULL,
            iva REAL NOT NULL,
            total REAL NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()


def pedir_numero_decimal(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("Error: escribe un número válido.")


def pedir_numero_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Error: escribe un número entero.")


def registrar_venta():
    producto = input("Producto: ").strip().title()
    cantidad = pedir_numero_entero("Cantidad: ")
    precio = pedir_numero_decimal("Precio: ")

    ahora = datetime.now()
    fecha = ahora.strftime("%Y-%m-%d")
    hora = ahora.strftime("%H:%M:%S")

    subtotal = cantidad * precio
    iva = subtotal * 0.16
    total = subtotal + iva

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO ventas (
            fecha, hora, producto, cantidad, precio, subtotal, iva, total
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (fecha, hora, producto, cantidad, precio, subtotal, iva, total))

    conexion.commit()
    conexion.close()

    print("Venta registrada correctamente.")
    print(f"Total: ${total:.2f}")


def mostrar_ventas():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, fecha, hora, producto, cantidad, precio, total
        FROM ventas
        ORDER BY id DESC
    """)

    ventas = cursor.fetchall()
    conexion.close()

    print("----- VENTAS REGISTRADAS -----")

    if not ventas:
        print("No hay ventas registradas.")
        return

    for venta in ventas:
        id_venta, fecha, hora, producto, cantidad, precio, total = venta
        print(
            f"ID: {id_venta} | {fecha} {hora} | {producto} | "
            f"Cantidad: {cantidad} | Precio: ${precio:.2f} | Total: ${total:.2f}"
        )


def mostrar_total_vendido():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(subtotal), SUM(iva), SUM(total), SUM(cantidad)
        FROM ventas
    """)

    resultado = cursor.fetchone()
    conexion.close()

    subtotal, iva, total, cantidad = resultado

    if subtotal is None:
        subtotal = 0
        iva = 0
        total = 0
        cantidad = 0

    print("----- RESUMEN GENERAL -----")
    print(f"Subtotal vendido: ${subtotal:.2f}")
    print(f"IVA generado: ${iva:.2f}")
    print(f"Total vendido: ${total:.2f}")
    print(f"Cantidad total vendida: {cantidad}")


def mostrar_ventas_por_producto():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT producto, SUM(cantidad), SUM(total)
        FROM ventas
        GROUP BY producto
        ORDER BY SUM(total) DESC
    """)

    resultados = cursor.fetchall()
    conexion.close()

    print("----- VENTAS POR PRODUCTO -----")

    if not resultados:
        print("No hay ventas registradas.")
        return

    for producto, cantidad, total in resultados:
        print(f"{producto} | Cantidad: {cantidad} | Total: ${total:.2f}")


def mostrar_ventas_por_dia():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT fecha, SUM(cantidad), SUM(total)
        FROM ventas
        GROUP BY fecha
        ORDER BY fecha
    """)

    resultados = cursor.fetchall()
    conexion.close()

    print("----- VENTAS POR DÍA -----")

    if not resultados:
        print("No hay ventas registradas.")
        return

    for fecha, cantidad, total in resultados:
        print(f"{fecha} | Cantidad: {cantidad} | Total: ${total:.2f}")


def eliminar_venta():
    mostrar_ventas()

    id_venta = pedir_numero_entero("Escribe el ID de la venta que quieres eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM ventas WHERE id = ?", (id_venta,))

    conexion.commit()

    if cursor.rowcount > 0:
        print("Venta eliminada correctamente.")
    else:
        print("No se encontró una venta con ese ID.")

    conexion.close()


def menu():
    crear_tabla()

    while True:
        print("\n===== SISTEMA DE VENTAS CON SQL =====")
        print("1. Registrar venta")
        print("2. Mostrar ventas")
        print("3. Mostrar resumen general")
        print("4. Mostrar ventas por producto")
        print("5. Mostrar ventas por día")
        print("6. Eliminar venta")
        print("7. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_venta()
        elif opcion == "2":
            mostrar_ventas()
        elif opcion == "3":
            mostrar_total_vendido()
        elif opcion == "4":
            mostrar_ventas_por_producto()
        elif opcion == "5":
            mostrar_ventas_por_dia()
        elif opcion == "6":
            eliminar_venta()
        elif opcion == "7":
            print("Programa cerrado.")
            break
        else:
            print("Opción no válida.")


menu()