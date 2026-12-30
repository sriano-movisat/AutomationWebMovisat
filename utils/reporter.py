"""Reporter de consola: loguea cada paso/aserción de un flujo en vivo y arma
el resumen final (totales + éxitos/fallos) al terminar el test.

Uso dentro de un flujo (tests/movisat/<modulo>/<submodulo>.py), ver Regla 5
de naming-conventions.md:

    with reporter.paso(1, "Completar usuario y contraseña, enviar el formulario"):
        AuthFlow(page).iniciar_sesion(usuario_valido, password_valido)

    with reporter.asercion("Valida que el login redirigió a /main"):
        expect(page).to_have_url(re.compile(r"/main"))

El fixture `reporter` (conftest.py) crea una instancia nueva por test y llama
a `reporte_final()` en su teardown, así que el resumen se imprime siempre —
test en verde o en rojo.

Solo símbolos ASCII en los mensajes (nada de emojis/Unicode): la consola de
Windows por defecto usa cp1252/cp437, que no los puede codificar y tira
UnicodeEncodeError apenas se corre con -s (stdout sin capturar).
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Iterator


class _Color:
    RESET = "\033[0m"
    NEGRITA = "\033[1m"
    VERDE = "\033[32m"
    ROJO = "\033[31m"
    AMARILLO = "\033[33m"
    AZUL = "\033[34m"
    GRIS = "\033[90m"


_ANCHO_LINEA = 80


@dataclass
class EjecucionReporter:
    """Acumula pasos/aserciones de un test y loguea en vivo + resumen final."""

    nombre_test: str
    pasos_total: int = field(default=0, init=False)
    pasos_ok: int = field(default=0, init=False)
    pasos_fail: int = field(default=0, init=False)
    aserciones_total: int = field(default=0, init=False)
    aserciones_ok: int = field(default=0, init=False)
    aserciones_fail: int = field(default=0, init=False)

    @contextmanager
    def paso(self, numero: int, descripcion: str) -> Iterator[None]:
        """Loguea un paso del TC (Sección 2 — Paso a paso) y su resultado."""
        self.pasos_total += 1
        print(f"{_Color.AZUL}{_Color.NEGRITA}>> PASO {numero}{_Color.RESET} - {descripcion}")
        try:
            yield
        except Exception as error:
            self.pasos_fail += 1
            print(f"{_Color.ROJO}   [FAIL] PASO {numero}{_Color.RESET} - {error}")
            raise
        else:
            self.pasos_ok += 1
            print(f"{_Color.VERDE}   [OK] PASO {numero}{_Color.RESET}")

    @contextmanager
    def asercion(self, descripcion: str) -> Iterator[None]:
        """Loguea una aserción (Sección 3 — Aserciones) y su resultado."""
        self.aserciones_total += 1
        print(f"{_Color.AMARILLO}   -> ASERCION{_Color.RESET} - {descripcion}")
        try:
            yield
        except Exception as error:
            self.aserciones_fail += 1
            print(f"{_Color.ROJO}      [FAIL] ASERCION{_Color.RESET} - {error}")
            raise
        else:
            self.aserciones_ok += 1
            print(f"{_Color.VERDE}      [OK] ASERCION{_Color.RESET}")

    def reporte_final(self) -> None:
        """Imprime el resumen final — se llama siempre, test en verde o en rojo."""
        linea = "-" * _ANCHO_LINEA
        print(f"\n{_Color.NEGRITA}{linea}{_Color.RESET}")
        print(f"{_Color.NEGRITA}  REPORTE - {self.nombre_test}{_Color.RESET}")
        print(linea)
        print(f"  Total de pasos:      {self.pasos_total}")
        print(f"  {_Color.VERDE}Pasos cumplidos:     {self.pasos_ok}{_Color.RESET}")
        color_pasos_fail = _Color.ROJO if self.pasos_fail else _Color.GRIS
        print(f"  {color_pasos_fail}Pasos fallidos:      {self.pasos_fail}{_Color.RESET}")
        print(f"  Total de aserciones: {self.aserciones_total}")
        print(f"  {_Color.VERDE}Aserciones exitosas: {self.aserciones_ok}{_Color.RESET}")
        color_aserc_fail = _Color.ROJO if self.aserciones_fail else _Color.GRIS
        print(f"  {color_aserc_fail}Aserciones fallidas: {self.aserciones_fail}{_Color.RESET}")
        print(f"{_Color.NEGRITA}{linea}{_Color.RESET}\n")
