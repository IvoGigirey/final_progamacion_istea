
"""Aplicación de consola para gestionar tickets de soporte técnico."""

import logging
from collections import Counter

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from src.tickets import (
    buscar_ticket_por_id,
    cambiar_estado_ticket,
    crear_ticket,
    eliminar_ticket,
    listar_tickets,
    modificar_ticket,
)

logger = logging.getLogger(__name__)

console = Console()


def mostrar_menu():
    """Muestra las opciones disponibles del sistema."""
    console.print(
        Panel(
            "[bold cyan]SISTEMA DE GESTIÓN DE TICKETS[/bold cyan]\n"
            "[white]Soporte Técnico[/white]",
            border_style="cyan"
        )
    )

    opciones = [
        "1. Crear ticket",
        "2. Listar tickets",
        "3. Buscar ticket por ID",
        "4. Modificar ticket",
        "5. Cambiar estado",
        "6. Eliminar ticket",
        "7. Mostrar estadísticas",
        "8. Salir"
    ]

    for opcion in opciones:
        console.print(f"[cyan]{opcion}[/cyan]")


def pedir_id():
    """Solicita y valida el identificador de un ticket.

    Returns:
        int: Identificador ingresado por el usuario.

    """
    while True:
        try:
            ticket_id = int(Prompt.ask("Ingrese el ID del ticket"))

            if ticket_id <= 0:
                console.print("[red]El ID debe ser mayor a cero.[/red]")
                continue

            return ticket_id

        except ValueError:
            console.print("[red]Ingrese un número entero válido.[/red]")


def pedir_prioridad():
    """Solicita una prioridad válida.

    Returns:
        str: Prioridad seleccionada.

    """
    return Prompt.ask(
        "Seleccione la prioridad",
        choices=["alta", "media", "baja"],
        default="media"
    )


def pedir_estado():
    """Solicita un estado válido.

    Returns:
        str: Estado seleccionado.

    """
    return Prompt.ask(
        "Seleccione el estado",
        choices=["abierto", "en_curso", "resuelto"],
        default="abierto"
    )


def mostrar_detalle(ticket):
    """Muestra los datos completos de un ticket.

    Args:
        ticket (dict): Información del ticket.

    """
    console.print(
        Panel(
            f"[bold]ID:[/bold] {ticket['id']}\n"
            f"[bold]Título:[/bold] {ticket['titulo']}\n"
            f"[bold]Descripción:[/bold] {ticket['descripcion']}\n"
            f"[bold]Prioridad:[/bold] {ticket['prioridad']}\n"
            f"[bold]Estado:[/bold] {ticket['estado']}\n"
            f"[bold]Fecha:[/bold] {ticket['fecha_creacion']}",
            title="Detalle del ticket",
            border_style="green"
        )
    )


def opcion_crear_ticket():
    """Solicita los datos y registra un nuevo ticket."""
    console.print("\n[bold cyan]CREAR TICKET[/bold cyan]")

    titulo = Prompt.ask("Ingrese el título")
    descripcion = Prompt.ask("Ingrese la descripción")
    prioridad = pedir_prioridad()

    try:
        ticket = crear_ticket(titulo, descripcion, prioridad)

        console.print(
            f"\n[green]Ticket creado correctamente. ID: "
            f"{ticket['id']}[/green]"
        )

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def opcion_listar_tickets():
    """Muestra todos los tickets registrados."""
    tickets = listar_tickets()

    if not tickets:
        console.print("[yellow]No hay tickets registrados.[/yellow]")
        return

    tabla = Table(title="Listado de tickets")

    tabla.add_column("ID", justify="center", style="cyan")
    tabla.add_column("Título", style="white")
    tabla.add_column("Prioridad", justify="center")
    tabla.add_column("Estado", justify="center")
    tabla.add_column("Fecha de creación")

    for ticket in tickets:
        tabla.add_row(
            str(ticket["id"]),
            ticket["titulo"],
            ticket["prioridad"],
            ticket["estado"],
            ticket["fecha_creacion"]
        )

    console.print(tabla)


def opcion_buscar_ticket():
    """Busca y muestra un ticket mediante su ID."""
    ticket_id = pedir_id()
    ticket = buscar_ticket_por_id(ticket_id)

    if ticket:
        mostrar_detalle(ticket)
    else:
        console.print("[red]No se encontró el ticket.[/red]")


def opcion_modificar_ticket():
    """Permite modificar los datos de un ticket."""
    ticket_id = pedir_id()
    ticket = buscar_ticket_por_id(ticket_id)

    if not ticket:
        console.print("[red]No se encontró el ticket.[/red]")
        return

    console.print("[yellow]Deje los campos vacíos para conservar "
                  "los datos actuales.[/yellow]")

    titulo = Prompt.ask(
        "Nuevo título",
        default=ticket["titulo"]
    )

    descripcion = Prompt.ask(
        "Nueva descripción",
        default=ticket["descripcion"]
    )

    prioridad = Prompt.ask(
        "Nueva prioridad",
        choices=["alta", "media", "baja"],
        default=ticket["prioridad"]
    )

    try:
        ticket = modificar_ticket(
            ticket_id,
            titulo,
            descripcion,
            prioridad
        )

        console.print("[green]Ticket modificado correctamente.[/green]")

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def opcion_cambiar_estado():
    """Permite actualizar el estado de un ticket."""
    ticket_id = pedir_id()
    nuevo_estado = pedir_estado()

    try:
        cambiar_estado_ticket(ticket_id, nuevo_estado)

        console.print("[green]Estado actualizado correctamente.[/green]")

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def opcion_eliminar_ticket():
    """Elimina un ticket previa confirmación."""
    ticket_id = pedir_id()
    ticket = buscar_ticket_por_id(ticket_id)

    if not ticket:
        console.print("[red]No se encontró el ticket.[/red]")
        return

    mostrar_detalle(ticket)

    confirmacion = Prompt.ask(
        "¿Desea eliminar este ticket?",
        choices=["si", "no"],
        default="no"
    )

    if confirmacion == "si":
        try:
            eliminar_ticket(ticket_id)
            console.print("[green]Ticket eliminado correctamente.[/green]")

        except ValueError as error:
            console.print(f"[red]Error: {error}[/red]")
    else:
        console.print("[yellow]Operación cancelada.[/yellow]")


def opcion_estadisticas():
    """Muestra estadísticas de tickets por estado y prioridad."""
    tickets = listar_tickets()

    if not tickets:
        console.print("[yellow]No hay datos para mostrar.[/yellow]")
        return

    estados = Counter(ticket["estado"] for ticket in tickets)
    prioridades = Counter(ticket["prioridad"] for ticket in tickets)

    tabla = Table(title="Estadísticas de tickets")

    tabla.add_column("Categoría", style="cyan")
    tabla.add_column("Tipo", style="white")
    tabla.add_column("Cantidad", justify="center", style="green")

    for estado in ["abierto", "en_curso", "resuelto"]:
        tabla.add_row("Estado", estado, str(estados[estado]))

    for prioridad in ["alta", "media", "baja"]:
        tabla.add_row(
            "Prioridad",
            prioridad,
            str(prioridades[prioridad])
        )

    console.print(tabla)
    console.print(
        f"\n[bold]Total de tickets: {len(tickets)}[/bold]"
    )


def ejecutar_programa():
    """Ejecuta el menú principal de la aplicación."""
    while True:
        console.clear()
        mostrar_menu()

        opcion = Prompt.ask(
            "\nSeleccione una opción",
            choices=["1", "2", "3", "4", "5", "6", "7", "8"]
        )

        try:
            if opcion == "1":
                opcion_crear_ticket()

            elif opcion == "2":
                opcion_listar_tickets()

            elif opcion == "3":
                opcion_buscar_ticket()

            elif opcion == "4":
                opcion_modificar_ticket()

            elif opcion == "5":
                opcion_cambiar_estado()

            elif opcion == "6":
                opcion_eliminar_ticket()

            elif opcion == "7":
                opcion_estadisticas()

            elif opcion == "8":
                console.print(
                    "\n[bold green]Gracias por utilizar el sistema.[/bold green]"
                )
                break

        except (OSError, ValueError) as error:
            console.print(f"\n[red]Error del sistema: {error}[/red]")

        except Exception:
            logger.exception("Se produjo un error inesperado.")

            console.print(
                "\n[red]Se produjo un error inesperado. "
                "Consulte el archivo de registros.[/red]"
            )

        if opcion != "8":
            Prompt.ask("\nPresione ENTER para continuar", default="")
            


if __name__ == "__main__":
    print("Directorio actual:", __import__("os").getcwd())
    print("Tickets encontrados:", listar_tickets())

    ejecutar_programa()