"""Tests de prestamos.py. Ejecútalos con: python -m pytest

Estos tests de prestar() y dias_de_atraso() son el modelo: un test por cada
regla del docstring. Escribe los de devolver(), calcular_multa() y renovar()
con el mismo estilo, antes de implementar cada función.
"""

from datetime import date, timedelta

import pytest

from prestamos import calcular_multa, devolver, dias_de_atraso, prestar

HOY = date(2026, 11, 2)


def prestamo(id_, libro_id, usuario, devuelto=None):
    """Arma un préstamo de ejemplo para los tests."""
    return {
        "id": id_,
        "libro_id": libro_id,
        "usuario": usuario,
        "fecha_prestamo": date(2026, 10, 20),
        "fecha_limite": date(2026, 11, 3),
        "devuelto": devuelto,
        "renovado": False,
    }


def test_prestar_devuelve_el_prestamo_y_lo_pone_al_final():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    nuevo = prestar(prestamos, "L2", "Carlos Huamán", HOY)
    assert nuevo == {
        "id": 2,
        "libro_id": "L2",
        "usuario": "Carlos Huamán",
        "fecha_prestamo": HOY,
        "fecha_limite": date(2026, 11, 16),
        "devuelto": None,
        "renovado": False,
    }
    assert prestamos[-1] == nuevo
    assert len(prestamos) == 2


def test_prestar_quita_los_espacios_del_usuario():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "   Ana Quispe  ", HOY)
    assert nuevo["usuario"] == "Ana Quispe"


def test_prestar_usuario_vacio_da_error():
    prestamos = []
    with pytest.raises(ValueError, match="El usuario no puede estar vacío"):
        prestar(prestamos, "L1", "    ", HOY)
    assert prestamos == []


def test_prestar_libro_ya_prestado_da_error():
    prestamos = [prestamo(1, "L7", "Ana Quispe")]
    with pytest.raises(ValueError, match="El libro L7 ya está prestado"):
        prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert len(prestamos) == 1


def test_prestar_un_libro_devuelto_se_puede_volver_a_prestar():
    prestamos = [prestamo(1, "L7", "Ana Quispe", devuelto=date(2026, 11, 1))]
    nuevo = prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert nuevo["id"] == 2


def test_prestar_usuario_con_3_prestamos_activos_da_error():
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(2, "L2", "Ana Quispe"),
        prestamo(3, "L3", "Ana Quispe"),
    ]
    with pytest.raises(ValueError, match="El usuario ya tiene 3 préstamos activos"):
        prestar(prestamos, "L4", "Ana Quispe", HOY)
    assert len(prestamos) == 3


def test_prestar_en_lista_vacia_usa_el_id_1():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "Ana Quispe", HOY)
    assert nuevo["id"] == 1


def test_prestar_usa_el_id_mas_alto_mas_uno():
    # Los préstamos 2, 3 y 4 se borraron del registro: el id nuevo no debe repetir ninguno.
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(5, "L5", "Carlos Huamán"),
    ]
    nuevo = prestar(prestamos, "L9", "Rosa Condori", HOY)
    assert nuevo["id"] == 6


def test_dias_de_atraso_devuelto_un_dia_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 9)) == 0


def test_dias_de_atraso_devuelto_una_semana_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 3)) == 0



def test_devolver_guarda_la_fecha_en_el_prestamo_correcto():
    otro = prestamo(1, "L1", "Ana")
    elegido = prestamo(8, "L2", "Juan")

    devolver([otro, elegido], 8, HOY)

    assert elegido["devuelto"] == HOY
    assert otro["devuelto"] is None


def test_devolver_retorna_el_prestamo_correcto():
    otro = prestamo(1, "L1", "Ana")
    elegido = prestamo(8, "L2", "Juan")

    resultado = devolver([otro, elegido], 8, HOY)

    assert resultado is elegido


def test_devolver_id_inexistente_da_error():
    prestamos = [prestamo(1, "L1", "Ana")]

    with pytest.raises(ValueError, match=r"^No existe el préstamo 8$"):
        devolver(prestamos, 8, HOY)


def test_devolver_ya_devuelto_conserva_la_fecha_original():
    primera_fecha = date(2026, 11, 1)
    elegido = prestamo(8, "L2", "Juan", devuelto=primera_fecha)

    with pytest.raises(ValueError, match=r"^El préstamo 8 ya fue devuelto$"):
        devolver([elegido], 8, HOY)

    assert elegido["devuelto"] == primera_fecha




def test_calcular_multa_prestamo_sin_devolver_da_error():
    elegido = prestamo(8, "L2", "Juan")

    with pytest.raises(ValueError, match=r"^El préstamo 8 no ha sido devuelto$"):
        calcular_multa(elegido)


@pytest.mark.parametrize(("dias", "centimos"), [
    (-1, 0),
    (0, 0),
    (1, 50),
    (4, 200),
    (19, 950),
    (20, 1000),
    (21, 1000),
])
def test_calcular_multa_por_dias_de_atraso(dias, centimos):
    elegido = prestamo(8, "L2", "Juan")
    elegido["devuelto"] = elegido["fecha_limite"] + timedelta(days=dias)

    multa = calcular_multa(elegido)

    assert type(multa) is int
    assert multa == centimos


@pytest.mark.parametrize(("dias", "esperado"), [(0, 0), (1, 1)])
def test_dias_de_atraso_en_el_limite_y_al_dia_siguiente(dias, esperado):
    fecha_devolucion = HOY + timedelta(days=dias)
    assert dias_de_atraso(HOY, fecha_devolucion) == esperado