from flask import Flask, render_template, jsonify
print("APP INICIADO")

app = Flask(__name__)

# ==========================
# DATOS EN MEMORIA
# ==========================

categorias = [
    {"id": 1, "nombre": "Periféricos"},
    {"id": 2, "nombre": "Monitores"},
    {"id": 3, "nombre": "Componentes"}
]

proveedores = [
    {"id": 1, "nombre": "TecnoChile", "contacto": "ventas@tecnochile.cl"},
    {"id": 2, "nombre": "CompuStore", "contacto": "contacto@compustore.cl"},
    {"id": 3, "nombre": "MegaPC", "contacto": "ventas@megapc.cl"}
]

productos = [
    {
        "id": 1,
        "nombre": "Teclado Gamer",
        "precio": 29990,
        "stock": 10,
        "categoria_id": 1,
        "proveedor_id": 1
    },
    {
        "id": 2,
        "nombre": "Mouse Logitech",
        "precio": 18990,
        "stock": 15,
        "categoria_id": 1,
        "proveedor_id": 2
    },
    {
        "id": 3,
        "nombre": "Monitor Samsung",
        "precio": 159990,
        "stock": 5,
        "categoria_id": 2,
        "proveedor_id": 3
    }
]

# ==========================
# RUTAS HTML
# ==========================

@app.route("/")
def inicio():
    return render_template(
        "inicio.html",
        total_productos=len(productos),
        total_categorias=len(categorias),
        total_proveedores=len(proveedores)
    )


@app.route("/productos")
def lista_productos():
    return render_template("lista.html", productos=productos)


@app.route("/productos/<int:id>")
def detalle_producto(id):
    producto = next((p for p in productos if p["id"] == id), None)

    if producto is None:
        return "Producto no encontrado", 404

    categoria = next((c for c in categorias if c["id"] == producto["categoria_id"]), None)
    proveedor = next((p for p in proveedores if p["id"] == producto["proveedor_id"]), None)

    return render_template(
        "detalle.html",
        producto=producto,
        categoria=categoria,
        proveedor=proveedor
    )

# ==========================
# API REST
# ==========================

@app.route("/api/productos")
def api_productos():
    return jsonify(productos)


@app.route("/api/productos/<int:id>")
def api_producto(id):
    producto = next((p for p in productos if p["id"] == id), None)

    if producto is None:
        return jsonify({"error": "Producto no encontrado"}), 404

    return jsonify(producto)

# ==========================
# EJECUCIÓN
# ==========================

if __name__ == "__main__":
    app.run(debug=True)