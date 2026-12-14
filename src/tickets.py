
"""Funciones para gestionar los tickets de soporte técnico."""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)

from src.almacenamiento import cargar_tickets, guardar_tickets

ESTADOS_VALIDOS = ["abierto", "en_curso", "resuelto"]
PRIORIDADES_VALIDAS = ["alta", "media", "baja"]

def validar_datos(titulo, descripcion, prioridad):
    """Valida los datos ingresados para crear o modificar un ticket.

    Args:
        titulo (str): Título del incidente.
        descripcion (str): Descripción del incidente.
        prioridad (str): Prioridad seleccionada.

    Raises:
        ValueError: Cuando algún dato no cumple las condiciones.

    """
    if not isinstance(titulo, str) or not titulo.strip():
        raise ValueError("El título debe ser un texto no vacío.")

    if not isinstance(descripcion, str) or not descripcion.strip():
        raise ValueError("La descripción debe ser un texto no vacío.")

    if not isinstance(prioridad, str):
        raise TypeError("La prioridad debe ser un texto válido.")

    if prioridad.lower() not in PRIORIDADES_VALIDAS:
        raise ValueError("La prioridad seleccionada no es válida.")


def generar_id(tickets):
    """Genera un identificador único para un nuevo ticket.

    Args:
        tickets (list): Tickets registrados.

    Returns:
        int: Próximo identificador disponible.

    """
    if not tickets:
        return 1

    return max(ticket["id"] for ticket in tickets) + 1


def crear_ticket(titulo, descripcion, prioridad):
    """Registra un nuevo ticket de soporte.

    Args:
        titulo (str): Título del incidente.
        descripcion (str): Descripción del problema.
        prioridad (str): Prioridad del ticket.

    Returns:
        dict: Ticket creado.

    """
    if not titulo.strip():
        raise ValueError("El título no puede estar vacío.")

    if not descripcion.strip():
        raise ValueError("La descripción no puede estar vacía.")

    validar_datos(titulo, descripcion, prioridad)
    prioridad = prioridad.lower()

    if prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("La prioridad seleccionada no es válida.")

    tickets = cargar_tickets()

    nuevo_ticket = {
        "id": generar_id(tickets),
        "titulo": titulo.strip(),
        "descripcion": descripcion.strip(),
        "prioridad": prioridad,
        "estado": "abierto",
        "fecha_creacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tickets.append(nuevo_ticket)
    guardar_tickets(tickets)
    logger.info("Se creó el ticket ID: %s", nuevo_ticket["id"])

    return nuevo_ticket


def listar_tickets():
    """Obtiene todos los tickets registrados.

    Returns:
        list: Lista de tickets.

    """
    return cargar_tickets()


def buscar_ticket_por_id(ticket_id):
    """Busca un ticket mediante su identificador.

    Args:
        ticket_id (int): Identificador del ticket.

    Returns:
        dict | None: Ticket encontrado o None.

    """
    tickets = cargar_tickets()

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def modificar_ticket(ticket_id, titulo, descripcion, prioridad):
    """Modifica los datos principales de un ticket.

    Args:
        ticket_id (int): Identificador del ticket.
        titulo (str): Nuevo título.
        descripcion (str): Nueva descripción.
        prioridad (str): Nueva prioridad.

    Returns:
        dict: Ticket modificado.

    Raises:
        ValueError: Si los datos no son válidos o no existe el ticket.

    """
    if not titulo.strip():
        raise ValueError("El título no puede estar vacío.")

    if not descripcion.strip():
        raise ValueError("La descripción no puede estar vacía.")

    prioridad = prioridad.lower()

    if prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("La prioridad no es válida.")

    tickets = cargar_tickets()

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["titulo"] = titulo.strip()
            ticket["descripcion"] = descripcion.strip()
            ticket["prioridad"] = prioridad

            guardar_tickets(tickets)
            logger.info("Se modificó el ticket ID: %s", ticket_id)
            return ticket

    raise ValueError("No se encontró el ticket solicitado.")


def cambiar_estado_ticket(ticket_id, nuevo_estado):
    """Actualiza el estado de un ticket.

    Args:
        ticket_id (int): Identificador del ticket.
        nuevo_estado (str): Nuevo estado.

    Returns:
        dict: Ticket actualizado.

    Raises:
        ValueError: Si el estado no es válido o no existe el ticket.

    """
    nuevo_estado = nuevo_estado.lower()

    if nuevo_estado not in ESTADOS_VALIDOS:
        raise ValueError("El estado seleccionado no es válido.")

    tickets = cargar_tickets()

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["estado"] = nuevo_estado
            guardar_tickets(tickets)
            logger.info(
                "Se cambió el estado del ticket ID: %s a %s",
                ticket_id,
                nuevo_estado
            )
            return ticket

    raise ValueError("No se encontró el ticket solicitado.")


def eliminar_ticket(ticket_id):
    """Elimina un ticket mediante su identificador.

    Args:
        ticket_id (int): Identificador del ticket.

    Returns:
        dict: Ticket eliminado.

    Raises:
        ValueError: Si no existe el ticket.

    """
    tickets = cargar_tickets()

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket_eliminado = ticket
            tickets.remove(ticket)
            guardar_tickets(tickets)
            logger.info("Se eliminó el ticket ID: %s", ticket_id)
            return ticket_eliminado

    raise ValueError("No se encontró el ticket solicitado.")


