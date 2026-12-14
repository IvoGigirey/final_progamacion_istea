
"""Aplicación web para gestionar tickets de soporte técnico."""

from flask import Flask, render_template, request, redirect
from src.tickets import (
    cambiar_estado_ticket,
    listar_tickets,
    crear_ticket,
    buscar_ticket_por_id,
    modificar_ticket,
    eliminar_ticket
)

from src.reportes import obtener_estadisticas

app = Flask(__name__)


@app.route("/")
def inicio():
    """Muestra la página principal."""
    return render_template("index.html")


@app.route("/estadisticas")
def mostrar_estadisticas():
    """Muestra las estadísticas de los tickets."""

    tickets = listar_tickets()
    estadisticas = obtener_estadisticas(tickets)

    return render_template(
        "estadisticas.html",
        estadisticas=estadisticas
    )


@app.route("/eliminar/<int:ticket_id>", methods=["POST"])
def borrar_ticket(ticket_id):
    """Elimina un ticket del sistema."""

    try:
        eliminar_ticket(ticket_id)
        return redirect("/tickets")

    except ValueError as error:
        return str(error), 404

@app.route("/ticket/<int:ticket_id>")
def detalle_ticket(ticket_id):
    """Muestra los detalles de un ticket."""
    ticket = buscar_ticket_por_id(ticket_id)

    if ticket is None:
        return "Ticket no encontrado", 404

    return render_template("detalle_ticket.html", ticket=ticket)


@app.route("/modificar/<int:ticket_id>", methods=["GET", "POST"])
def editar_ticket(ticket_id):
    """Permite modificar los datos de un ticket."""

    ticket = buscar_ticket_por_id(ticket_id)

    if ticket is None:
        return "Ticket no encontrado", 404

    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        descripcion = request.form.get("descripcion", "")
        prioridad = request.form.get("prioridad", "")

        try:
            modificar_ticket(
                ticket_id,
                titulo,
                descripcion,
                prioridad
            )
            return redirect(f"/ticket/{ticket_id}")

        except ValueError as error:
            return render_template(
                "modificar_ticket.html",
                ticket=ticket,
                error=str(error)
            )

    return render_template("modificar_ticket.html", ticket=ticket)


@app.route("/estado/<int:ticket_id>", methods=["POST"])
def actualizar_estado(ticket_id):
    """Actualiza el estado de un ticket."""

    nuevo_estado = request.form.get("estado", "")

    try:
        cambiar_estado_ticket(ticket_id, nuevo_estado)
        return redirect(f"/ticket/{ticket_id}")

    except ValueError as error:
        return str(error), 400

@app.route("/tickets")
def mostrar_tickets():
    """Muestra todos los tickets registrados."""
    tickets = listar_tickets()
    return render_template("tickets.html", tickets=tickets)


@app.route("/crear", methods=["GET", "POST"])
def nuevo_ticket():
    """Muestra el formulario y registra un nuevo ticket."""
    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        descripcion = request.form.get("descripcion", "")
        prioridad = request.form.get("prioridad", "")

        try:
            crear_ticket(titulo, descripcion, prioridad)
            return redirect("/tickets")
        except ValueError as error:
            return render_template("crear_ticket.html", error=str(error))

    return render_template("crear_ticket.html")


@app.errorhandler(404)
def pagina_no_encontrada(error):
    """Muestra una página cuando la ruta solicitada no existe."""
    return render_template(
        "error.html",
        codigo=404,
        mensaje="La página que estás buscando no existe."
    ), 404


@app.errorhandler(500)
def error_interno(error):
    """Registra y muestra los errores internos del servidor."""
    app.logger.error(
        "Error interno del servidor: %s",
        error
    )

    return render_template(
        "error.html",
        codigo=500,
        mensaje="Ocurrió un error interno. Intente nuevamente más tarde."
    ), 500


if __name__ == "__main__":
    app.run(debug=True)
