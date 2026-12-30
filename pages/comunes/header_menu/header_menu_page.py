"""Page Object para el Header / Menú principal de navegación."""
from playwright.sync_api import Locator, Page
from pytest_playwright.pytest_playwright import page


class HeaderMenuPage:
    """Interacción UI pura sobre el menú de navegación superior."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.menu_principal: Locator = page.locator("#menu-principal")
        self.menu_usuario: Locator = page.locator("a.salir-link")
        self.opcion_cerrar_sesion: Locator = page.locator(
            ".ant-dropdown-menu-item", has_text="Cerrar sesión"
        )

    def abrir_menu(self, nombre: str) -> None:
        self.menu_principal.get_by_text(nombre, exact=True).click()

    def abrir_menu_usuario(self) -> None:
        self.menu_usuario.click()

    def cerrar_sesion(self) -> None:
        self.opcion_cerrar_sesion.click()
        self.page.wait_for_timeout(2000)  # Espera para que se complete la redirección a /login