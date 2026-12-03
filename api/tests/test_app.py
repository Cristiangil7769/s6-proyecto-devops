import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from app import app

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert data["service"] == "catalogo-api"

def test_documentos_endpoint_lista_completa():
    client = app.test_client()
    response = client.get("/api/documentos")
    assert response.status_code == 200
    data = response.get_json()
    assert "documentos" in data
    assert data["total"] == 5
    assert len(data["documentos"]) == 5

def test_documentos_endpoint_filtro_categoria():
    client = app.test_client()
    response = client.get("/api/documentos?categoria=Normativa")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 2
    for doc in data["documentos"]:
        assert doc["categoria"] == "Normativa"