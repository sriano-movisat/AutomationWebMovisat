"""Page Object para la ventana "Áreas y zonas" (Cartografía > Herramientas > Polígonos)."""
import re

from playwright.sync_api import Locator, Page


class AreasYZonasPage:
    """Interacción UI pura sobre la ventana "Áreas y zonas" y su asistente de creación."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.asistente = page.locator("app-zone-editor-next")
        self.titulo_con_contador: Locator = page.get_by_text(
            re.compile(r"Áreas y zonas \(\d+\)")
        ).first
        self.boton_anadir: Locator = page.get_by_role("button", name="Añadir")
        self.campo_categoria: Locator = self.asistente.get_by_role(
            "combobox", name="dropdownlist"
        )
        self.campo_nombre_zona: Locator = self.asistente.get_by_role(
            "textbox", name="Nombre de la zona"
        )
        self.radio_zonas_administrativas: Locator = self.asistente.get_by_text(
            "Zonas administrativas", exact=True
        )
        self.campo_buscar_municipio: Locator = self.asistente.get_by_role(
            "textbox", name="Buscar", exact=True
        )
        self.boton_siguiente: Locator = self.asistente.get_by_role(
            "button", name="Siguiente"
        )
        self.boton_finalizar: Locator = self.asistente.get_by_role(
            "button", name="Finalizar"
        )

    def obtener_total_zonas(self) -> int:
        texto = self.titulo_con_contador.inner_text()
        return int(re.search(r"\((\d+)\)", texto).group(1))

    def abrir_formulario_creacion(self) -> None:
        self.boton_anadir.click()

    def elegir_categoria(self, categoria: str) -> None:
        self.campo_categoria.click()
        self.page.get_by_role("option", name=categoria).click()

    def completar_nombre_zona(self, nombre: str) -> None:
        self.campo_nombre_zona.fill(nombre)

    def elegir_metodo_zonas_administrativas(self) -> None:
        self.radio_zonas_administrativas.click()

    def buscar_municipio(self, texto: str) -> None:
        self.campo_buscar_municipio.fill(texto)

    def sugerencia_municipio(self, texto_sugerencia: str) -> Locator:
        return self.asistente.get_by_role("button", name=texto_sugerencia)

    def avanzar(self) -> None:
        self.boton_siguiente.click()

    def finalizar(self) -> None:
        self.boton_finalizar.click()

    def fila_zona_por_nombre(self, nombre_exacto: str) -> Locator:
        return self.page.get_by_role("row").filter(
            has=self.page.get_by_role("gridcell", name=nombre_exacto, exact=True)
        ).first
