# TC-28: EcoSAT NP | Login - Intento de login con campos vacíos resalta los campos en rojo [ExplorerTesting]
"""Flujo completo (TC) del submódulo Login > Intento de login con campos vacíos."""
import re

from playwright.sync_api import Page, expect

from flows.common.auth_flow import AuthFlow
from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage
from utils.reporter import EjecucionReporter


def flujo_intento_login_campos_vacios(
    page: Page,
    base_url: str,
    reporter: EjecucionReporter,
) -> None:
    """TC-28: al pulsar 'Entrar' sin completar ningún campo, el formulario resalta los
    campos 'Usuario' y 'Contraseña' en rojo y el usuario permanece en la pantalla de login."""
    ################################################################################
    ################################################################################
    # SECCIÓN 1: BASE
    page.goto(base_url)
    login_page = FormularioLoginPage(page)
    auth_flow = AuthFlow(page)

    ################################################################################
    ################################################################################
    # SECCIÓN 2: PASO A PASO
    with reporter.paso(1, "Pulsar el botón 'Entrar' sin ingresar datos en ningún campo"):
        auth_flow.enviar_formulario_vacio()
    
    page.wait_for_timeout(2000) 

    ################################################################################
    ################################################################################
    # SECCIÓN 3: ASERCIONES
    with reporter.asercion("Valida que el campo 'Usuario' se resalta con borde rojo"):
        expect(login_page.campo_usuario).to_have_class(re.compile(r"ant-input-status-error"))
    with reporter.asercion("Valida que el campo 'Contraseña' se resalta con borde rojo"):
        expect(login_page.campo_password).to_have_class(re.compile(r"ant-input-status-error"))
    with reporter.asercion("Valida que el usuario permanece en la pantalla de login"):
        expect(page).to_have_url(re.compile(r"/login"))
    with reporter.asercion(
        "Valida que se muestra el mensaje de error 'No se pudo establecer conexión con "
        "el servidor'"
    ):
        expect(login_page.alerta_error).to_contain_text(
            "No se pudo establecer conexión con el servidor"
        )
