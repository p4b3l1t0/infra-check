"""Logica de verificacion de conectividad TCP para hosts de infraestructura."""

import socket


def verificar_puerto(host, puerto, timeout=3):
    """
    Intenta abrir una conexion TCP al host y puerto indicados.

    Args:
        host (str): Direccion IP o nombre de dominio.
        puerto (int): Puerto a verificar.
        timeout (int): Segundos maximos de espera para la conexion.

    Returns:
        tuple: (estado, detalle) donde estado es 'OK' o 'FALLA' y detalle
            describe el resultado en texto corto.
    """
    try:
        with socket.create_connection((host, puerto), timeout=timeout):
            return ("OK", "Puerto accesible")
    except socket.timeout:
        return ("FALLA", "Tiempo de espera agotado")
    except socket.gaierror:
        return ("FALLA", "No se pudo resolver el host")
    except ConnectionRefusedError:
        return ("FALLA", "Conexion rechazada")
    except OSError as error:
        return ("FALLA", f"Error de red: {error}")


def escanear_hosts(lista_hosts, timeout=3):
    """
    Recorre una lista de hosts y verifica la disponibilidad de cada puerto.

    Args:
        lista_hosts (list): Lista de diccionarios con claves nombre, host y puerto.
        timeout (int): Tiempo maximo por verificacion en segundos.

    Returns:
        list: Resultados del escaneo, uno por cada host de entrada.
    """
    resultados = []

    for registro in lista_hosts:
        estado, detalle = verificar_puerto(
            registro["host"],
            registro["puerto"],
            timeout=timeout,
        )
        resultados.append(
            {
                "nombre": registro["nombre"],
                "host": registro["host"],
                "puerto": registro["puerto"],
                "estado": estado,
                "detalle": detalle,
            }
        )

    return resultados
