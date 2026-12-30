"""Suite Regression — set amplio por área/sprint."""
import pytest

from tests.movisat.cartografia.areas_zonas_crear_zona_administrativa_municipio import (
    flujo_areas_zonas_crear_zona_administrativa_municipio as
    _flujo_areas_zonas_crear_zona_administrativa_municipio,
)
from tests.movisat.login.intento_login_campos_vacios import (
    flujo_intento_login_campos_vacios as _flujo_intento_login_campos_vacios,
)
from tests.movisat.login.recuperar_password_solicita_codigo import (
    flujo_recuperar_password_solicita_codigo as _flujo_recuperar_password_solicita_codigo,
)


@pytest.mark.regression
def test_areas_zonas_crear_zona_administrativa_municipio(
    ecosat_np_mo_administrador_page, reporter
):
    # TC-290: EcoSAT NP | Areas y zonas - Crear zona administrativa con buscador de municipio
    # [ENP-4173, ENP-4174]
    """Valida el flujo principal de creacion del asistente de zonas: Categoria -> Metodo de
    definicion -> buscador de municipio normalizado."""
    _flujo_areas_zonas_crear_zona_administrativa_municipio(
        ecosat_np_mo_administrador_page, reporter
    )


@pytest.mark.regression
def test_login_recuperar_password_solicita_codigo(page, base_url, usuario_valido, reporter):
    # TC-29: EcoSAT NP | Login - Flujo de recuperación de contraseña solicita código por
    # correo [ExplorerTesting]
    """Valida que el flujo alterno de recuperación de contraseña solicita correctamente
    el código de verificación por correo."""
    _flujo_recuperar_password_solicita_codigo(page, base_url, usuario_valido, reporter)


@pytest.mark.regression
def test_login_intento_campos_vacios(page, base_url, reporter):
    # TC-28: EcoSAT NP | Login - Intento de login con campos vacíos resalta los campos en
    # rojo [ExplorerTesting]
    """Valida que intentar iniciar sesión sin completar los campos resalta 'Usuario' y
    'Contraseña' en rojo sin salir de la pantalla de login."""
    _flujo_intento_login_campos_vacios(page, base_url, reporter)
