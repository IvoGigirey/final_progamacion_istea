
"""Funciones para generar estadísticas de los tickets."""

def obtener_estadisticas(tickets):
    """Calcula la cantidad de tickets según su estado.

    Args:
        tickets (list): Lista de tickets registrados.

    Returns:
        dict: Cantidades totales y por estado.

    """
    total = len(tickets)

    abiertos = sum(
        1 for ticket in tickets
        if ticket.get("estado") == "abierto"
    )

    en_curso = sum(
        1 for ticket in tickets
        if ticket.get("estado") == "en_curso"
    )

    resueltos = sum(
        1 for ticket in tickets
        if ticket.get("estado") == "resuelto"
    )

    return {
        "total": total,
        "abiertos": abiertos,
        "en_curso": en_curso,
        "resueltos": resueltos
    }
