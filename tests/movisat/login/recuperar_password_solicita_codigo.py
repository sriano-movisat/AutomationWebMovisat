# TC-29: EcoSAT NP | Login - Flujo de recuperación de contraseña solicita código por correo [ExplorerTesting]
"""Flujo completo (TC) del submódulo Login > Recuperación de contraseña (solicita código)."""
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from flows.comunes.formulario_login.formulario_login_recuperar_password_flow import (
    RecuperarPasswordFlow,
)
from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage
from utils.reporter import EjecucionReporter


def flujo_recuperar_password_solicita_codigo(
    page: Page,
    base_url: str,
    usuario_valido: str,
    reporter: EjecucionReporter,
) -> None:
    """TC-29: un usuario solicita el código de recuperación de contraseña por correo
    desde la pantalla de login."""
    ################################################################################
    ################################################################################
    # SECCIÓN 1: BASE
    page.goto(base_url)
    login_page = FormularioLoginPage(page)
    recuperar_password_flow = RecuperarPasswordFlow(page)

    ################################################################################
    ################################################################################
    # SECCIÓN 2: PASO A PASO
    with reporter.paso(1, "Ingresar un usuario válido en el campo 'Usuario'"):
        recuperar_password_flow.completar_usuario(usuario_valido)
    with reporter.paso(2, "Pulsar el enlace '¿No recuerda su contraseña?'"):
        recuperar_password_flow.pulsar_olvido_password()
    with reporter.paso(3, "Pulsar el botón 'Aceptar' del modal 'ATENCIÓN'"):
        recuperar_password_flow.aceptar_modal_atencion()
    page.wait_for_timeout(2000) 
    ################################################################################
    ################################################################################
    # SECCIÓN 3: ASERCIONES
    with reporter.asercion("Valida que el campo 'Usuario' muestra el valor ingresado"):
        expect(login_page.campo_usuario).to_have_value(usuario_valido)
    with reporter.asercion("Valida que el modal muestra el título 'Información'"):
        expect(login_page.titulo_modal_informacion).to_be_visible()
    with reporter.asercion(
        "Valida que se muestra el texto solicitando revisar el correo e ingresar el código"
    ):
        expect(login_page.modal_informacion).to_contain_text(
            "Revise la bandeja de entrada de su correo electrónico e introduzca el código "
            "que le hemos enviado para continuar"
        )
    with reporter.asercion("Valida que el modal muestra el campo 'Código' para ingresarlo"):
        expect(login_page.campo_codigo).to_be_visible()
    with reporter.asercion("Valida que el modal muestra el botón 'Cancelar'"):
        expect(login_page.boton_cancelar_informacion).to_be_visible()
    with reporter.asercion("Valida que el modal muestra el botón 'Aceptar'"):
        expect(login_page.boton_aceptar_informacion).to_be_visible()
