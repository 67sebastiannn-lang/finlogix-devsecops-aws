import os
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYz987654321"
from flask import Flask, jsonify, request

app = Flask(__name__)
API_SECRET_KEY = os.environ.get("API_SECRET_KEY", "")

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "LogixPay-API"}), 200

@app.route("/api/v1/auth/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    if data.get("usuario") == "transportista" and API_SECRET_KEY:
        return jsonify({"token": "demo-token-finlogix", "mensaje": "Autenticacion exitosa"}), 200
    return jsonify({"error": "Credenciales invalidas"}), 401

@app.route("/api/v1/liquidaciones", methods=["GET"])
def liquidaciones():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return jsonify({"error": "No autorizado"}), 401
    return jsonify({
        "empresa": "FinLogix Austral SpA",
        "liquidaciones": [
            {"guia": "GDE-4012", "ruta": "Temuco - Puerto Montt", "monto_clp": 850000, "estado": "Autorizada"},
            {"guia": "GDE-4019", "ruta": "Concepcion - Temuco", "monto_clp": 620000, "estado": "Pagada"}
        ]
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
