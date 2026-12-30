"""Flujo de negocio: cierre de sesión desde el menú de usuario (header)."""
from playwright.sync_api import Page

from pages.comunes.header_menu.header_menu_page import HeaderMenuPage


class HeaderMenuFlow:
    """Orquesta las acciones del menú de usuario ubicado en el header."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header_menu_page = HeaderMenuPage(page)

    def abrir_menu_usuario(self) -> None:
        self.header_menu_page.abrir_menu_usuario()

    def cerrar_sesion(self) -> None:
        self.header_menu_page.cerrar_sesion()
