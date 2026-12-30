# TC-290: EcoSAT NP | Areas y zonas - Crear zona administrativa con buscador de municipio
# [ENP-4173, ENP-4174]
"""Flujo completo (TC) de Cartografía > Herramientas > Polígonos > Áreas y zonas > Crear
zona administrativa con buscador de municipio."""
from playwright.sync_api import Page, expect

from flows.cartografia.herramientas.poligonos.areas_y_zonas_crear_zona_administrativa_flow import (
    AreasYZonasCrearZonaAdministrativaFlow,
)
from pages.cartografia.herramientas.poligonos.areas_y_zonas_page import AreasYZonasPage
from utils.reporter import EjecucionReporter


def flujo_areas_zonas_crear_zona_administrativa_municipio(
    ecosat_np_mo_administrador_page: Page, reporter: EjecucionReporter
) -> None:
    """TC-290: valida el flujo principal del asistente de "Áreas y zonas": Categoría ->
    Método de definición -> buscador de municipio normalizado, guardando la zona creada."""
    ################################################################################
    ################################################################################
    # SECCIÓN 1: BASE
    page = ecosat_np_mo_administrador_page
    areas_zonas_page = AreasYZonasPage(page)
    crear_zona_flow = AreasYZonasCrearZonaAdministrativaFlow(page)

    ################################################################################
    ################################################################################
    # SECCIÓN 2: PASO A PASO
    with reporter.paso(
        1, "Dirigirse a Gestion > Gestion espacial > Areas y zonas (o, equivalentemente, "
        "Cartografia > Herramientas > Poligonos -- mismo panel)"
    ):
        total_inicial = crear_zona_flow.abrir_areas_y_zonas()

    with reporter.paso(
        2, "Pulsar 'Añadir' y, en el paso '1o- Categoria', elegir cualquier categoria real "
        "(ZGN)"
    ):
        crear_zona_flow.iniciar_creacion_con_categoria(
            "ZGN - Zona Genericas", "QA Automatizacion Gijon"
        )

    with reporter.paso(
        3, "Elegir 'Zonas administrativas' en el paso '3o- Metodo de definicion' y escribir "
        "un municipio real ('Gijon') en 'Buscar municipio'"
    ):
        crear_zona_flow.elegir_metodo_zonas_administrativas_y_buscar_municipio(
            "Gijon", "GIJÓN, ASTURIAS"
        )

    with reporter.paso(4, "Guardar cambios"):
        crear_zona_flow.guardar()

    ################################################################################
    ################################################################################
    # SECCIÓN 3: ASERCIONES
    with reporter.asercion(
        "Valida que el total de zonas del titulo se incremento en 1 tras guardar "
        "(se visualizan los cambios en la tabla de areas y zonas)"
    ):
        expect(
            page.get_by_text(f"Áreas y zonas ({total_inicial + 1})", exact=True)
        ).to_be_visible()

    fila_creada = areas_zonas_page.fila_zona_por_nombre("GIJÓN")
    with reporter.asercion(
        "Valida que la categoria elegida ('ZGN - Zona Genericas') quedo aplicada a la zona "
        "creada (el asistente avanzo al siguiente paso sin error)"
    ):
        expect(
            fila_creada.get_by_role("gridcell", name="ZGN - Zona Genericas", exact=True)
        ).to_be_visible()
    with reporter.asercion(
        "Valida que el buscador de municipio devolvio una coincidencia normalizada real "
        "('GIJÓN') para el texto escrito ('Gijon')"
    ):
        expect(fila_creada).to_be_visible()
