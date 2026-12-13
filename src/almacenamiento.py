
"""Funciones para almacenar y recuperar tickets en formato JSON."""

import json
import os


RUTA_ARCHIVO = os.path.join("data", "tickets.json")


def cargar_tickets():
    """Lee los tickets almacenados en el archivo JSON.

    Returns:
        list: Lista de tickets registrados.
    """
    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
            tickets = json.load(archivo)

        if not isinstance(tickets, list):
            raise ValueError("El contenido del archivo no es una lista.")

        return tickets

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("El archivo JSON tiene un formato incorrecto.")


def guardar_tickets(tickets):
    """Guarda la lista de tickets en el archivo JSON.

    Args:
        tickets (list): Lista de tickets que se desea guardar.
    """
    os.makedirs(os.path.dirname(RUTA_ARCHIVO), exist_ok=True)

    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(tickets, archivo, indent=4, ensure_ascii=False)
