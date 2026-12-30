"""Flujo de negocio: entrar a una aplicación EcoSAT NP eligiendo proyecto y rol."""
from typing import Optional

from playwright.sync_api import Page

from pages.comunes.selector_proyecto_aplicacion.selector_proyecto_aplicacion_page import (
    SelectorProyectoAplicacionPage,
)


class SelectorProyectoAplicacionFlow:
    """Orquesta la entrada a una app de EcoSAT NP desde el panel posterior al login.

    La app elegida se abre en una pestaña nueva (comportamiento real de la
    plataforma) — este flow la captura y la devuelve para que el resto de
    pages/flows interactúen con ella.
    """

    def __init__(self, page: Page) -> None:
        self.page = page
        self.selector_page = SelectorProyectoAplicacionPage(page)

    def entrar_a_aplicacion(
        self,
        nombre_proyecto: str,
        nombre_aplicacion: str,
        rol: str,
        texto_busqueda_proyecto: Optional[str] = None,
    ) -> Page:
        self.selector_page.seleccionar_proyecto(nombre_proyecto, texto_busqueda_proyecto)
        with self.page.context.expect_page() as popup_info:
                self.selector_page.pulsar_aplicacion(nombre_aplicacion, rol)
        nueva_pagina = popup_info.value
        nueva_pagina.wait_for_load_state()
        return nueva_pagina
