"""Flask web interface for managing warehouses."""

from math import isfinite

from flask import (
    Blueprint,
    Flask,
    abort,
    current_app,
    redirect,
    render_template,
    request,
    url_for,
)

from varasto import Varasto

warehouse_routes = Blueprint("warehouse", __name__)


def _positive_number(value):
    """Convert a form value to a positive finite number."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None

    if not isfinite(number) or number <= 0:
        return None
    return number


def render_index(error=None, status=200):
    """Render the warehouse listing, optionally showing an error."""
    return render_template(
        "index.html",
        warehouses=current_app.config["WAREHOUSES"],
        error=error,
    ), status


def get_warehouse(warehouse_id):
    """Return a warehouse by its index or abort if it does not exist."""
    warehouses = current_app.config["WAREHOUSES"]
    if warehouse_id >= len(warehouses):
        abort(404)
    return warehouses[warehouse_id]


@warehouse_routes.get("/")
def index():
    """Show the warehouses."""
    return render_index()


@warehouse_routes.post("/warehouses")
def create_warehouse():
    """Create a warehouse from the submitted form."""
    name = request.form.get("name", "").strip()
    capacity = _positive_number(request.form.get("capacity"))
    if not name:
        return render_index("Warehouse name cannot be empty.", 400)
    if capacity is None:
        return render_index("Capacity must be a positive number.", 400)

    current_app.config["WAREHOUSES"].append({
        "name": name,
        "stock": Varasto(capacity),
    })
    return redirect(url_for("warehouse.index"))


@warehouse_routes.post("/warehouses/<int:warehouse_id>/add")
def add_items(warehouse_id):
    """Add items to a warehouse when there is enough capacity."""
    warehouse = get_warehouse(warehouse_id)
    amount = _positive_number(request.form.get("amount"))
    if amount is None:
        return render_index("Amount must be a positive number.", 400)
    available = warehouse["stock"].paljonko_mahtuu()
    if amount > available:
        return render_index(
            "Amount exceeds the warehouse's available capacity.",
            400,
        )

    warehouse["stock"].lisaa_varastoon(amount)
    return redirect(url_for("warehouse.index"))


@warehouse_routes.post("/warehouses/<int:warehouse_id>/remove")
def remove_items(warehouse_id):
    """Remove items from a warehouse when there is enough stock."""
    warehouse = get_warehouse(warehouse_id)
    amount = _positive_number(request.form.get("amount"))
    if amount is None:
        return render_index("Amount must be a positive number.", 400)
    if amount > warehouse["stock"].saldo:
        return render_index("Amount exceeds the current stock.", 400)

    warehouse["stock"].ota_varastosta(amount)
    return redirect(url_for("warehouse.index"))


def create_app():
    """Create the warehouse application."""
    application = Flask(__name__)
    application.config["WAREHOUSES"] = []
    application.register_blueprint(warehouse_routes)
    return application


app = create_app()


if __name__ == "__main__":
    app.run()
