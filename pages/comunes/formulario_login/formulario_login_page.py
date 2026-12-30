"""Page Object para la vista Formulario de Login."""
from playwright.sync_api import Locator, Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class FormularioLoginPage:
    """Interacción UI pura sobre el formulario de inicio de sesión."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.campo_usuario: Locator = page.locator('input[formcontrolname="userName"]')
        self.campo_password: Locator = page.locator('input[formcontrolname="password"]')
        self.boton_entrar: Locator = page.get_by_role("button", name="Entrar")
        self.alerta_ultimo_acceso: Locator = page.locator(".ant-alert-description")
        self.alerta_error: Locator = page.locator(".ant-alert-error")
        self.enlace_olvido_password: Locator = page.locator("a.login-form-forgot")
        self.modal_atencion: Locator = page.get_by_role("dialog").filter(has_text="ATENCIÓN")
        self.boton_aceptar_atencion: Locator = self.modal_atencion.get_by_role(
            "button", name="Aceptar"
        )
        self.modal_informacion: Locator = page.get_by_role("dialog").filter(
            has_text="Información"
        )
        self.titulo_modal_informacion: Locator = self.modal_informacion.get_by_text(
            "Información", exact=True
        )
        self.campo_codigo: Locator = self.modal_informacion.get_by_role(
            "textbox", name="Código"
        )
        self.boton_cancelar_informacion: Locator = self.modal_informacion.get_by_role(
            "button", name="Cancelar"
        )
        self.boton_aceptar_informacion: Locator = self.modal_informacion.get_by_role(
            "button", name="Aceptar"
        )

    def completar_usuario(self, usuario: str) -> None:
        self.campo_usuario.fill(usuario)

    def completar_password(self, password: str) -> None:
        self.campo_password.fill(password)

    def enviar(self) -> None:
        self.boton_entrar.click()

    def pulsar_olvido_password(self) -> None:
        self.enlace_olvido_password.click()

    def aceptar_modal_atencion(self) -> None:
        self.boton_aceptar_atencion.click()

    def descartar_modal_atencion_si_aparece(self) -> None:
        """El modal "ATENCIÓN" (aviso de último acceso) no aparece en todos los logins --
        cuando aparece, ya en /main, queda tapando la pantalla y bloquea cualquier click
        posterior (ej. seleccionar proyecto) hasta descartarlo."""
        try:
            self.modal_atencion.wait_for(state="visible", timeout=1000)
        except PlaywrightTimeoutError:
            return
        self.aceptar_modal_atencion()
