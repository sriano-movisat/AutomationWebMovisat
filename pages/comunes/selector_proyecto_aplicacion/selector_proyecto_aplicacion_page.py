"""Page Object para el selector de Proyecto/Aplicación mostrado tras el login."""
from typing import Optional

from playwright.sync_api import Page


class SelectorProyectoAplicacionPage:
    """Interacción UI pura sobre el panel de selección de Proyecto y Aplicación."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def seleccionar_proyecto(
        self, nombre_proyecto: str, texto_busqueda: Optional[str] = None
    ) -> None:
        # El panel "Proyectos" no siempre llega con la lista completa de proyectos del
        # usuario ya renderizada (depende de la cuenta/sesión) -- si se busca mientras
        # la lista real todavía está vacía/cargando, el filtro corre contra datos
        # vacíos y el click posterior no encuentra nada. Por eso se espera primero a
        # que el proyecto exista de verdad en la lista SIN FILTRAR (prueba de que ya
        # cargaron los datos reales) antes de tocar "Buscar".
        proyecto = self.page.get_by_text(nombre_proyecto, exact=True)
        proyecto.wait_for(state="visible")
        # Buscar por el nombre completo ("MOVISAT <proyecto>") puede no devolver
        # resultados -- confirmado en vivo por el usuario; por eso se admite un texto de
        # búsqueda más corto y específico (ej. solo "COGERSA") distinto del nombre exacto
        # que sí tiene el elemento a clickear.
        self.page.get_by_placeholder("Buscar", exact=True).fill(
            texto_busqueda or nombre_proyecto
        )
        # IMPORTANTE: clickear por get_by_text, NO por get_by_role("listitem", ...) --
        # confirmado en vivo que Playwright nunca logra resolver ese <li> por rol para
        # una acción de click (se queda esperando indefinidamente aunque el elemento
        # exista, sea visible y un click nativo de JS sí funcione), mientras que
        # get_by_text sobre el mismo elemento sí resuelve y clickea sin problema.
        proyecto.click()

    def pulsar_aplicacion(self, nombre_aplicacion: str, rol: str) -> None:
        # .first porque el panel de Aplicaciones puede renderizar el mismo set de
        # tarjetas duplicado (confirmado en vivo, un bug de la app no relacionado con
        # esta automatización) -- sin .first, el click sería ambiguo (strict mode).
        self.page.get_by_role("button").filter(has_text=nombre_aplicacion).filter(
            has_text=f"Rol: {rol}"
        ).first.click()
