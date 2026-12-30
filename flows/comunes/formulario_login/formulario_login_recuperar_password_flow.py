"""Flujo de negocio: recuperación de contraseña desde la pantalla de login."""
from playwright.sync_api import Page

from pages.comunes.formulario_login.formulario_login_page import FormularioLoginPage


class RecuperarPasswordFlow:
    """Orquesta el flujo de solicitud de código de recuperación de contraseña."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_page = FormularioLoginPage(page)

    def completar_usuario(self, usuario: str) -> None:
        self.login_page.completar_usuario(usuario)

    def pulsar_olvido_password(self) -> None:
        self.login_page.pulsar_olvido_password()

    def aceptar_modal_atencion(self) -> None:
        self.login_page.aceptar_modal_atencion()
