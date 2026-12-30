"""Flujo de negocio: navegar el menú lateral de EcoSAT NP hasta una vista."""
from playwright.sync_api import Page

from pages.comunes.menu_lateral_ecosat.menu_lateral_ecosat_page import (
    MenuLateralEcosatPage,
)


class MenuLateralEcosatFlow:
    """Orquesta el click secuencial por cada nivel del menú lateral hasta la vista final."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.menu_page = MenuLateralEcosatPage(page)

    def navegar(self, *etiquetas: str) -> None:
        for indice, etiqueta in enumerate(etiquetas):
            tuvo_que_expandir = self.menu_page.asegurar_menu_expandido()
            if tuvo_que_expandir:
                # Expandir el sidebar resetea el árbol a colapsado -- confirmado en
                # vivo que EcoSAT auto-colapsa el sidebar a modo icono tras clickear
                # un nivel intermedio, perdiendo el estado ya abierto de los niveles
                # anteriores. Hay que volver a abrirlos antes de continuar.
                for nivel_anterior in etiquetas[:indice]:
                    self.menu_page.clickear_nivel(nivel_anterior)
            self.menu_page.clickear_nivel(etiqueta)
