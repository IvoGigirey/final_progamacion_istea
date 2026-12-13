
"""Aplicación web para gestionar tickets de soporte técnico."""

from flask import Flask, render_template
from src.tickets import listar_tickets

app = Flask(__name__)


@app.route("/")
def inicio():
    """Muestra la página principal del sistema."""
    return render_template("index.html")


@app.route("/tickets")
def mostrar_tickets():
    """Muestra todos los tickets registrados."""
    tickets = listar_tickets()
    return render_template("tickets.html", tickets=tickets)


if __name__ == "__main__":
    app.run(debug=True)
