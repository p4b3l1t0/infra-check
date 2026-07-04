"""Generacion de reportes en consola y en archivo de texto."""

import os
from datetime import datetime

from colorama import Fore, Style, init
from tabulate import tabulate

init(autoreset=True)


def _etiqueta_estado(estado):
    """
    Devuelve el estado con color para la salida en terminal.

    Args:
        estado (str): Estado del servicio ('OK' o 'FALLA').

    Returns:
        str: Texto coloreado listo para imprimir.
    """
    if estado == "OK":
        return f"{Fore.GREEN}{estado}{Style.RESET_ALL}"
    return f"{Fore.RED}{estado}{Style.RESET_ALL}"


def mostrar_resumen_consola(resultados):
    """
    Muestra una tabla resumida en consola con los resultados del escaneo.

    Args:
        resultados (list): Lista de diccionarios con datos de cada host.
    """
    filas = []
    for item in resultados:
        filas.append(
            (
                item["nombre"],
                item["host"],
                item["puerto"],
                _etiqueta_estado(item["estado"]),
                item["detalle"],
            )
        )

    encabezados = ("Servicio", "Host", "Puerto", "Estado", "Detalle")
    print("\nResultado del escaneo:\n")
    print(tabulate(filas, headers=encabezados, tablefmt="grid"))

    total = len(resultados)
    activos = sum(1 for item in resultados if item["estado"] == "OK")
    print(f"\nResumen: {activos}/{total} servicios respondiendo.\n")


def guardar_reporte(resultados, carpeta_salida="reportes"):
    """
    Guarda un reporte en texto plano dentro de la carpeta indicada.

    Args:
        resultados (list): Lista de diccionarios con resultados del escaneo.
        carpeta_salida (str): Directorio donde se creara el archivo.

    Returns:
        str: Ruta completa del reporte generado.
    """
    os.makedirs(carpeta_salida, exist_ok=True)

    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"reporte_infra_{marca_tiempo}.txt"
    ruta_completa = os.path.join(carpeta_salida, nombre_archivo)

    filas = [
        (
            item["nombre"],
            item["host"],
            item["puerto"],
            item["estado"],
            item["detalle"],
        )
        for item in resultados
    ]

    encabezados = ("Servicio", "Host", "Puerto", "Estado", "Detalle")
    cuerpo_tabla = tabulate(filas, headers=encabezados, tablefmt="plain")

    with open(ruta_completa, "w", encoding="utf-8") as archivo:
        archivo.write("InfraCheck - Reporte de conectividad\n")
        archivo.write(f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        archivo.write("-" * 60 + "\n\n")
        archivo.write(cuerpo_tabla)
        archivo.write("\n")

    return ruta_completa
