"""Suite Smoke — un flujo crítico por módulo."""
import pytest

from tests.movisat.login.cerrar_sesion_menu_usuario import (
    flujo_cerrar_sesion_menu_usuario as _flujo_cerrar_sesion_menu_usuario,
)
from tests.movisat.login.login_usuario_valido import (
    flujo_login_usuario_valido as _flujo_login_usuario_valido,
)


@pytest.mark.smoke
def test_login_usuario_valido(page, base_url, usuario_valido, password_valido, reporter):
    # TC-26: EcoSAT NP | Login - Login exitoso con credenciales válidas [ExplorerTesting]
    """Valida que un usuario válido puede iniciar sesión correctamente en My Movisat."""
    _flujo_login_usuario_valido(page, base_url, usuario_valido, password_valido, reporter)


@pytest.mark.smoke
def test_login_cerrar_sesion_menu_usuario(
    page, base_url, usuario_valido, password_valido, reporter
):
    # TC-287: EcoSAT NP | Login - Cierre de sesión exitoso vía menú de usuario [ExplorerTesting]
    """Valida el ciclo completo de sesión (entrar y salir) cerrando sesión desde el menú
    de usuario."""
    _flujo_cerrar_sesion_menu_usuario(
        page, base_url, usuario_valido, password_valido, reporter
    )
