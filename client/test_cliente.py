"""Pruebas de comunicación cliente -> api. Corren dentro del contenedor cliente (red_consulta)."""
import pytest

from client import BASE_URL, request


def test_usa_nombre_de_servicio():
    assert BASE_URL == "http://api:8000"


def test_health():
    assert request("/health") == {"estado": "ok"}


def test_crear_y_consultar():
    creado = request("/items", method="POST", payload={"nombre": "pytest", "descripcion": "ida y vuelta"})
    assert request(f"/items/{creado['id']}") == creado


def test_listar_incluye_el_creado():
    creado = request("/items", method="POST", payload={"nombre": "lista", "descripcion": ""})
    assert creado in request("/items")


def test_item_inexistente_falla():
    with pytest.raises(SystemExit):
        request("/items/999999")
