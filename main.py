"""
InfraCheck - Verificador de conectividad para equipos de infraestructura.

Programa de consola que lee un inventario de hosts desde un archivo JSON,
verifica si los puertos TCP responden y genera un reporte en pantalla y en disco.
"""

import argparse
import sys

from modulos.escaneo import escanear_hosts
from modulos.reportes import guardar_reporte, mostrar_resumen_consola
from modulos.validadores import validar_archivo_hosts


def parsear_argumentos():
    """
    Define y procesa los argumentos de linea de comandos.

    Returns:
        argparse.Namespace: Objeto con los argumentos recibidos por el usuario.
    """
    parser = argparse.ArgumentParser(
        description="Verifica conectividad TCP de hosts definidos en un JSON."
    )
    parser.add_argument(
        "-a",
        "--archivo",
        default="datos/hosts.json",
        help="Ruta al archivo JSON con el inventario (default: datos/hosts.json)",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=int,
        default=3,
        help="Segundos de espera por host (default: 3)",
    )
    parser.add_argument(
        "-s",
        "--sin-archivo",
        action="store_true",
        help="No guarda reporte en disco, solo muestra resultados en consola",
    )
    return parser.parse_args()


def main():
    """Punto de entrada principal del programa."""
    argumentos = parsear_argumentos()

    try:
        hosts, errores_validacion = validar_archivo_hosts(argumentos.archivo)
    except FileNotFoundError as error:
        print(f"Error: {error}")
        sys.exit(1)

    if errores_validacion:
        print("Se encontraron problemas en el archivo de hosts:")
        for mensaje in errores_validacion:
            print(f"  - {mensaje}")

    if not hosts:
        print("No hay hosts validos para escanear.")
        sys.exit(1)

    print(f"Escaneando {len(hosts)} host(s)...")
    resultados = escanear_hosts(hosts, timeout=argumentos.timeout)
    mostrar_resumen_consola(resultados)

    if not argumentos.sin_archivo:
        ruta_reporte = guardar_reporte(resultados)
        print(f"Reporte guardado en: {ruta_reporte}")


if __name__ == "__main__":
    main()
