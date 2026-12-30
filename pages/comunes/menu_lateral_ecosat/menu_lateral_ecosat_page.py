"""Page Object para el menú lateral ("Main menu") de la app EcoSAT NP."""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Page

ANCHO_MINIMO_MENU_EXPANDIDO = 150


class MenuLateralEcosatPage:
    """Interacción UI pura sobre el menú de navegación lateral de EcoSAT NP."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.boton_menu = page.get_by_role("button", name="Menu", exact=True)
        # Por id, no por clase ".menu-container" -- esa clase matchea 2 elementos
        # distintos en el DOM (confirmado en vivo, rompería en "strict mode").
        self.contenedor_menu = page.locator("#menu-container")

    def asegurar_menu_expandido(self) -> bool:
        """Devuelve True si tuvo que clickear la hamburguesa para expandir el
        sidebar (estaba colapsado a modo icono)."""
        # El botón "Menu" (hamburguesa) alterna el sidebar entre dos modos: expandido
        # (250px, árbol inline con texto completo -- estable) y colapsado a solo
        # iconos (64px). En modo colapsado, clickear un item de nivel superior no
        # expande el árbol inline -- abre un flyout/overlay efímero que se cierra
        # solo, y el hijo (ej. "Herramientas") nunca llega a aparecer (confirmado en
        # vivo). El modo con el que arranca la sesión depende de una preferencia
        # persistida por usuario en el backend, no es consistente entre
        # sesiones/cuentas -- por eso se verifica el ancho real del contenedor en vez
        # de asumir un estado inicial.
        tuvo_que_expandir = False
        for _ in range(2):
            caja = self.contenedor_menu.bounding_box()
            if caja is not None and caja["width"] >= ANCHO_MINIMO_MENU_EXPANDIDO:
                return tuvo_que_expandir
            self.boton_menu.click()
            self.page.wait_for_timeout(300)
            tuvo_que_expandir = True
        return tuvo_que_expandir

    def clickear_nivel(self, etiqueta: str) -> None:
        elemento = self.page.get_by_text(etiqueta, exact=True)
        elemento.wait_for(state="visible")
        # El árbol lateral (Syncfusion TreeView) puede llegar ya expandido en este
        # nivel según el estado previo de la sesión/navegador -- confirmado en vivo
        # inspeccionando la clase del <li> (expandido = "...menu-expanded", colapsado
        # = sin esa clase). Clickear un nivel que ya está expandido lo COLAPSA en vez
        # de abrirlo, y entonces el hijo (ej. "Herramientas") nunca llega a aparecer
        # -- no es un timeout de inestabilidad, el click "funciona" pero en la
        # dirección contraria. Por eso sólo se clickea si todavía no está expandido.
        clase_li = elemento.evaluate("el => el.closest('li').className")
        if "menu-expanded" in clase_li:
            return
        # Justo tras abrir la app, el menú lateral puede además reconstruirse por
        # completo una vez llega de fondo la respuesta de /sso/menu/aplicacion/rol/...
        # (el backend arma el árbol de menú según rol/aplicación) -- confirmado en
        # vivo que si el click cae en esa ventana, el elemento original queda
        # "detached from the DOM" a mitad de click, y esto es intermitente (no
        # siempre reproducible). Por eso NO alcanza con subir el timeout (ya probado,
        # falla igual) -- se reintenta re-localizando el elemento desde cero.
        ultimo_error: PlaywrightError
        for _ in range(3):
            try:
                self.page.get_by_text(etiqueta, exact=True).click(timeout=10000)
                return
            except PlaywrightError as error:
                ultimo_error = error
        self._diagnosticar_fallo(etiqueta)
        raise ultimo_error

    def _diagnosticar_fallo(self, etiqueta: str) -> None:
        """Diagnóstico temporal: vuelca el estado real del menú en el instante exacto
        del fallo (no una captura tomada segundos después) para identificar la causa
        de raíz sin más rondas de adivinar-y-probar."""
        caja = self.contenedor_menu.bounding_box()
        print(f"\n[DIAGNOSTICO clickear_nivel({etiqueta!r})] ancho #menu-container = {caja}")
        for texto in ("Cartografía", "Herramientas", "Polígonos"):
            loc = self.page.get_by_text(texto, exact=True)
            cantidad = loc.count()
            if cantidad == 1:
                clase = loc.evaluate("el => el.closest('li') ? el.closest('li').className : 'SIN LI'")
                visible = loc.is_visible()
                print(
                    f"[DIAGNOSTICO] {texto!r}: count=1 clase={clase!r} visible={visible}"
                )
            else:
                print(f"[DIAGNOSTICO] {texto!r}: count={cantidad}")
