# TC-26: EcoSAT NP | Login - Login exitoso con credenciales válidas [ExplorerTesting]
"""Flujo completo (TC) del submódulo Login > Login con usuario válido."""
import re

from playwright.sync_api import Page, expect

from flows.common.auth_flow import AuthFlow
from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage
from utils.reporter import EjecucionReporter


def flujo_login_usuario_valido(
    page: Page,
    base_url: str,
    usuario_valido: str,
    password_valido: str,
    reporter: EjecucionReporter,
) -> None:
    """TC-26: un usuario válido inicia sesión correctamente en My Movisat."""
    ################################################################################
    ################################################################################
    # SECCIÓN 1: BASE
    page.goto(base_url)
    login_page = FormularioLoginPage(page)

    ################################################################################
    ################################################################################
    # SECCIÓN 2: PASO A PASO
    with reporter.paso(1, "Completar usuario y contraseña, y enviar el formulario de login"):
        AuthFlow(page).iniciar_sesion(usuario_valido, password_valido)

    ################################################################################
    ################################################################################
    # SECCIÓN 3: ASERCIONES
    # Esta primera aserción va ANTES que las demás a propósito: el aviso de
    # "último acceso" es transitorio — aparece apenas se envía el formulario y
    # desaparece ~2s después al redirigir a /main. Si se chequeara después de
    # validar la URL, ya habría desaparecido.
    with reporter.asercion(
        "Valida que se muestra el aviso de último acceso exitoso (se ignora la hora exacta: "
        "corre en otro huso horario que el del entorno)"
    ):
        expect(login_page.alerta_ultimo_acceso).to_contain_text(
            re.compile(r"La última vez que accedio a la plataforma fue \d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2}")
        )
    with reporter.asercion("Valida que el login redirigió a la pantalla principal (/main)"):
        expect(page).to_have_url(re.compile(r"/main"))
    with reporter.asercion("Valida que el formulario de login ya no está visible (sesión iniciada)"):
        expect(login_page.campo_usuario).not_to_be_visible()
    with reporter.asercion("Valida que se ve la pantalla post-login (buscador de proyectos/apps)"):
        expect(page.get_by_placeholder("Buscar")).to_be_visible()
