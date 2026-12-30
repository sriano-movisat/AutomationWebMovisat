"""Flujo de negocio: autenticación en EcoSAT NP."""
from playwright.sync_api import Page

from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage


class AuthFlow:
    """Orquesta el login — punto único de autenticación para las demás flows."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_page = FormularioLoginPage(page)

    def iniciar_sesion(self, usuario: str, password: str) -> None:
        self.login_page.completar_usuario(usuario)
        self.login_page.completar_password(password)
        self.login_page.enviar()
        self.login_page.descartar_modal_atencion_si_aparece()

    def enviar_formulario_vacio(self) -> None:
        self.login_page.enviar()
