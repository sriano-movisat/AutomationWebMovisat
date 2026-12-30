"""Flujo de negocio: crear una zona de tipo "Zonas administrativas" en Áreas y zonas."""
from playwright.sync_api import Page

from flows.comunes.menu_lateral_ecosat.menu_lateral_ecosat_navegar_flow import (
    MenuLateralEcosatFlow,
)
from pages.cartografia.herramientas.poligonos.areas_y_zonas_page import AreasYZonasPage


class AreasYZonasCrearZonaAdministrativaFlow:
    """Orquesta el asistente de "Áreas y zonas": Categoría -> Método de definición ->
    buscador de municipio -> guardar."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.areas_zonas_page = AreasYZonasPage(page)
        self._menu_flow = MenuLateralEcosatFlow(page)

    def abrir_areas_y_zonas(self) -> int:
        self._menu_flow.navegar("Cartografía", "Herramientas", "Polígonos")
        return self.areas_zonas_page.obtener_total_zonas()

    def iniciar_creacion_con_categoria(self, categoria: str, nombre_zona: str) -> None:
        self.areas_zonas_page.abrir_formulario_creacion()
        self.areas_zonas_page.elegir_categoria(categoria)
        self.areas_zonas_page.completar_nombre_zona(nombre_zona)
        self.areas_zonas_page.avanzar()

    def elegir_metodo_zonas_administrativas_y_buscar_municipio(
        self, municipio_busqueda: str, sugerencia_esperada: str
    ) -> None:
        self.areas_zonas_page.elegir_metodo_zonas_administrativas()
        self.areas_zonas_page.buscar_municipio(municipio_busqueda)
        self.areas_zonas_page.sugerencia_municipio(sugerencia_esperada).click()
        self.areas_zonas_page.avanzar()  # paso 3 del asistente: Ubicación (sin campos)
        self.areas_zonas_page.avanzar()  # paso 4 del asistente: Resumen

    def guardar(self) -> None:
        self.areas_zonas_page.finalizar()
