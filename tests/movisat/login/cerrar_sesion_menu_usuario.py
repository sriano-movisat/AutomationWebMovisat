# TC-287: EcoSAT NP | Login - Cierre de sesión exitoso vía menú de usuario [ExplorerTesting]
"""Flujo completo (TC) del submódulo Login > Cierre de sesión vía menú de usuario."""
import re

from playwright.sync_api import Page, expect

from flows.common.auth_flow import AuthFlow
from flows.comunes.header_menu.header_menu_cerrar_sesion_flow import HeaderMenuFlow
from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage
from utils.reporter import EjecucionReporter


def flujo_cerrar_sesion_menu_usuario(
    page: Page,
    base_url: str,
    usuario_valido: str,
    password_valido: str,
    reporter: EjecucionReporter,
) -> None:
    """TC-287: un usuario con sesión activa cierra sesión desde el menú de usuario."""
    ################################################################################
    ################################################################################
    # SECCIÓN 1: BASE
    page.goto(base_url)
    login_page = FormularioLoginPage(page)
    header_menu_flow = HeaderMenuFlow(page)

    ################################################################################
    ################################################################################
    # SECCIÓN 2: PASO A PASO
    with reporter.paso(1, "Completar usuario y contraseña, y enviar el formulario de login"):
        AuthFlow(page).iniciar_sesion(usuario_valido, password_valido)
    with reporter.paso(
        2, "Pulsar el menú de usuario (nombre del usuario, esquina superior derecha)"
    ):
        header_menu_flow.abrir_menu_usuario()
    with reporter.paso(3, "Pulsar la opción 'Cerrar sesión'"):
        header_menu_flow.cerrar_sesion()

    ################################################################################
    ################################################################################
    # SECCIÓN 3: ASERCIONES
    with reporter.asercion("Valida que cerrar sesión redirige a la pantalla de login (/login)"):
        expect(page).to_have_url(re.compile(r"/login"))
    with reporter.asercion(
        "Valida que el campo de usuario del formulario de login vuelve a estar visible "
        "(sesión cerrada)"
    ):
        expect(login_page.campo_usuario).to_be_visible()
    with reporter.asercion(
        "Valida que el campo de contraseña también vuelve a estar visible (formulario completo)"
    ):
        expect(login_page.campo_password).to_be_visible()
