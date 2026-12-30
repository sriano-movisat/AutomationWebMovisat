"""Fixtures raíz: sesión autenticada y datos compartidos entre suites."""
import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

from flows.common.auth_flow import AuthFlow
from flows.comunes.selector_proyecto_aplicacion.selector_proyecto_aplicacion_entrar_flow import (
    SelectorProyectoAplicacionFlow,
)
from utils.reporter import EjecucionReporter

load_dotenv()

_BASE_URL_POR_AMBIENTE = {
    "dev": "NP_BASE_URL_DEV",
    "pre": "NP_BASE_URL_PRE",
    "staging": "NP_BASE_URL_STAGING",
}


@pytest.fixture(scope="session")
def base_url() -> str:
    """URL base según NP_ENV (dev | pre | staging) definido en .env."""
    ambiente = os.environ.get("NP_ENV", "dev")
    try:
        env_var = _BASE_URL_POR_AMBIENTE[ambiente]
    except KeyError:
        raise ValueError(
            f"NP_ENV={ambiente!r} inválido — valores aceptados: "
            f"{', '.join(_BASE_URL_POR_AMBIENTE)}"
        ) from None
    return os.environ[env_var]


@pytest.fixture(scope="session")
def usuario_valido() -> str:
    """Usuario de prueba con credenciales válidas, definido en .env (NP_USERNAME)."""
    return os.environ["NP_USERNAME"]


@pytest.fixture(scope="session")
def password_valido() -> str:
    """Password del usuario de prueba, definido en .env (NP_PASSWORD)."""
    return os.environ["NP_PASSWORD"]


@pytest.fixture
def authenticated_page(
    page: Page, base_url: str, usuario_valido: str, password_valido: str
) -> Page:
    """Punto único de login — las flows no deben reimplementar autenticación."""
    page.goto(base_url)
    AuthFlow(page).iniciar_sesion(usuario_valido, password_valido)
    return page


@pytest.fixture
def ecosat_np_mo_administrador_page(authenticated_page: Page) -> Page:
    """Pestaña de EcoSAT NP ya dentro de MOVISAT COGERSA con rol MO Administrador —
    punto único de entrada a la app para ese rol; las flows no deben reimplementar
    la selección de proyecto/aplicación."""
    flow = SelectorProyectoAplicacionFlow(authenticated_page)
    return flow.entrar_a_aplicacion(
        nombre_proyecto="MOVISAT COGERSA",
        nombre_aplicacion="EcoSAT Administrador",
        rol="MO Administrador",
        texto_busqueda_proyecto="COGERSA",
    )


@pytest.fixture
def reporter(request) -> EjecucionReporter:
    """Log en vivo de pasos/aserciones + resumen final — ver Regla 5 de
    naming-conventions.md. El resumen se imprime en el teardown, así que
    corre siempre, test en verde o en rojo."""
    rep = EjecucionReporter(nombre_test=request.node.name)
    yield rep
    rep.reporte_final()
