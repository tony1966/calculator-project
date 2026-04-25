from flask import Flask, send_from_directory, request, jsonify
from calculator import logic
import os

app = Flask(__name__, static_folder="static")

@app.route("/")
def index():
    """Serves the main calculator page."""
    return send_from_directory(app.static_folder, "index.html")

@app.route("/api/add", methods=["POST"])
def add():
    data = request.json
    result = logic.add(data["a"], data["b"])
    return jsonify({"result": result})

@app.route("/api/subtract", methods=["POST"])
def subtract():
    data = request.json
    result = logic.subtract(data["a"], data["b"])
    return jsonify({"result": result})

@app.route("/api/multiply", methods=["POST"])
def multiply():
    data = request.json
    result = logic.multiply(data["a"], data["b"])
    return jsonify({"result": result})

@app.route("/api/divide", methods=["POST"])
def divide():
    data = request.json
    try:
        result = logic.divide(data["a"], data["b"])
        return jsonify({"result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/power", methods=["POST"])
def power():
    data = request.json
    result = logic.power(data["a"], data["b"])
    return jsonify({"result": result})

@app.route("/api/sqrt", methods=["POST"])
def sqrt():
    data = request.json
    try:
        result = logic.sqrt(data["a"])
        return jsonify({"result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/scientific/sin", methods=["POST"])
def scientific_sin():
    data = request.json
    result = logic.sin(data["a"])
    return jsonify({"result": result})

@app.route("/api/scientific/cos", methods=["POST"])
def scientific_cos():
    data = request.json
    result = logic.cos(data["a"])
    return jsonify({"result": result})

@app.route("/api/scientific/tan", methods=["POST"])
def scientific_tan():
    data = request.json
    try:
        result = logic.tan(data["a"])
        return jsonify({"result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/scientific/log", methods=["POST"])
def scientific_log():
    data = request.json
    try:
        result = logic.log10(data["a"])
        return jsonify({"result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/scientific/ln", methods=["POST"])
def scientific_ln():
    data = request.json
    try:
        result = logic.ln(data["a"])
        return jsonify({"result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/static/<path:path>")
def serve_static(path):
    """Serves other static files (CSS, JS)."""
    return send_from_directory(app.static_folder, path)

if __name__ == "__main__":
    app.run(debug=True)
