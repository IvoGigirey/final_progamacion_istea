
"""Funciones para almacenar y recuperar tickets en formato JSON."""

import json
import logging
import os

logger = logging.getLogger(__name__)

# Directorio principal del proyecto.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Rutas de almacenamiento.
RUTA_ARCHIVO = os.path.join(BASE_DIR, "data", "tickets.json")
RUTA_LOG = os.path.join(BASE_DIR, "logs", "helpdesk.log")

# Crear la carpeta de registros si no existe.
os.makedirs(os.path.dirname(RUTA_LOG), exist_ok=True)

# Configurar el registro de eventos.
logging.basicConfig(
    filename=RUTA_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def cargar_tickets():
    """Lee los tickets almacenados en el archivo JSON.

    Returns:
        list: Lista de tickets registrados.

    """
    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
            tickets = json.load(archivo)

        if not isinstance(tickets, list):
            raise TypeError("El contenido del archivo no es una lista.")

        return tickets

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as error:
        logger.error("Error al leer el archivo JSON: %s", error)
        raise ValueError("El archivo JSON tiene un formato incorrecto.") from error

    except OSError as error:
        logger.error("Error de lectura: %s", error)
        raise


def guardar_tickets(tickets):
    """Guarda la lista de tickets en el archivo JSON.

    Args:
        tickets (list): Lista de tickets que se desea guardar.

    """
    try:
        os.makedirs(os.path.dirname(RUTA_ARCHIVO), exist_ok=True)

        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(tickets, archivo, indent=4, ensure_ascii=False)

    except OSError as error:
        logger.error("Error al guardar tickets: %s", error)
        raise
