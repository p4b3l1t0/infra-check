"""Funciones para validar datos de entrada del inventario de hosts."""

import json
import os


def normalizar_host(nombre_host):
    """
    Limpia espacios y convierte el nombre a minusculas.

    Args:
        nombre_host (str): Nombre o direccion del host.

    Returns:
        str: Host normalizado listo para usar en consultas.
    """
    return nombre_host.strip().lower()


def es_puerto_valido(puerto):
    """
    Verifica que el puerto este dentro del rango permitido por TCP/UDP.

    Args:
        puerto (int): Numero de puerto a evaluar.

    Returns:
        bool: True si el puerto es valido, False en caso contrario.
    """
    return isinstance(puerto, int) and 1 <= puerto <= 65535


def validar_archivo_hosts(ruta_archivo):
    """
    Comprueba que el archivo exista y tenga un formato JSON valido.

    Valida la estructura minima esperada: una lista de diccionarios con
    las claves 'nombre', 'host' y 'puerto'.

    Args:
        ruta_archivo (str): Ruta al archivo JSON con el inventario.

    Returns:
        tuple: (hosts_validos, errores) donde hosts_validos es una lista
            de diccionarios y errores es una lista de mensajes str.

    Raises:
        FileNotFoundError: Si la ruta no apunta a un archivo existente.
    """
    if not os.path.isfile(ruta_archivo):
        raise FileNotFoundError(f"No se encontro el archivo: {ruta_archivo}")

    errores = []
    hosts_validos = []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            contenido = json.load(archivo)
    except json.JSONDecodeError as error:
        errores.append(f"JSON invalido: {error}")
        return hosts_validos, errores

    if not isinstance(contenido, list):
        errores.append("El archivo debe contener una lista de hosts.")
        return hosts_validos, errores

    for indice, registro in enumerate(contenido, start=1):
        if not isinstance(registro, dict):
            errores.append(f"Registro {indice}: debe ser un diccionario.")
            continue

        claves_requeridas = ("nombre", "host", "puerto")
        faltantes = [clave for clave in claves_requeridas if clave not in registro]
        if faltantes:
            errores.append(
                f"Registro {indice}: faltan las claves {', '.join(faltantes)}."
            )
            continue

        puerto = registro["puerto"]
        if not es_puerto_valido(puerto):
            errores.append(f"Registro {indice}: puerto invalido ({puerto}).")
            continue

        host_limpio = normalizar_host(registro["host"])
        if not host_limpio:
            errores.append(f"Registro {indice}: el campo host esta vacio.")
            continue

        hosts_validos.append(
            {
                "nombre": registro["nombre"].strip(),
                "host": host_limpio,
                "puerto": puerto,
            }
        )

    return hosts_validos, errores
