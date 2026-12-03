import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS_SIMULADOS = [
    {
        "id": "DOC-001",
        "titulo": "Manual de Procedimientos Administrativos Internos",
        "categoria": "Normativa",
        "version": "v2.4",
        "fecha_actualizacion": "2026-10-15",
        "estado": "Vigente"
    },
    {
        "id": "DOC-002",
        "titulo": "Protocolo de Seguridad y Respaldo de Información",
        "categoria": "Seguridad",
        "version": "v1.8",
        "fecha_actualizacion": "2026-11-02",
        "estado": "Vigente"
    },
    {
        "id": "DOC-003",
        "titulo": "Instructivo de Solicitud de Compras y Viáticos",
        "categoria": "Finanzas",
        "version": "v3.1",
        "fecha_actualizacion": "2026-09-20",
        "estado": "Vigente"
    },
    {
        "id": "DOC-004",
        "titulo": "Política de Control de Versiones y Continuidad Operativa",
        "categoria": "Normativa",
        "version": "v1.2",
        "fecha_actualizacion": "2026-11-28",
        "estado": "Vigente"
    },
    {
        "id": "DOC-005",
        "titulo": "Guía de Inducción para Personal Administrativo",
        "categoria": "Recursos Humanos",
        "version": "v2.0",
        "fecha_actualizacion": "2026-08-10",
        "estado": "Vigente"
    }
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "catalogo-api",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("FLASK_ENV", "production"),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    categoria = request.args.get("categoria", "").strip()
    if categoria and categoria.lower() != "todas":
        filtrados = [
            doc for doc in DOCUMENTOS_SIMULADOS
            if doc["categoria"].lower() == categoria.lower()
        ]
    else:
        filtrados = DOCUMENTOS_SIMULADOS

    categorias_disponibles = sorted(list({doc["categoria"] for doc in DOCUMENTOS_SIMULADOS}))

    return jsonify({
        "total": len(filtrados),
        "categorias": categorias_disponibles,
        "documentos": filtrados
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)