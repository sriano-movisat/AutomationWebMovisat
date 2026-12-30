<#
.SYNOPSIS
    Corre pytest con el Python del venv del proyecto, sin importar desde qué
    carpeta se invoque ni si el venv está activado en la sesión actual.

.DESCRIPTION
    Resuelve la raíz del proyecto a partir de la ubicación de este script (no
    del directorio actual), y llama a .venv\Scripts\python.exe -m pytest
    reenviando todos los argumentos tal cual. pytest ya resuelve pytest.ini y
    conftest.py subiendo directorios solo, así que esto solo evita tener que
    activar el venv o escribir la ruta completa a python.exe cada vez.

.EXAMPLE
    .\run_test.ps1 "tests\movisat\login\formulario_login.py::flujo_login_usuario_valido"

.EXAMPLE
    .\run_test.ps1 -m smoke -v

.EXAMPLE
    .\run_test.ps1 tests\suites\test_smoke.py --headed
#>
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$PytestArgs
)

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    Write-Error "No se encontró $PythonExe -- revisa que el venv esté creado en la raíz del proyecto."
    exit 1
}

# Los node-ids de test (tests\movisat\...::flujo_x, tests\suites\test_x.py)
# son siempre relativos a la raíz del proyecto -- nos paramos ahí sin
# importar desde qué carpeta se haya invocado este script.
Push-Location $ProjectRoot
& $PythonExe -m pytest @PytestArgs
$ExitCode = $LASTEXITCODE
Pop-Location
exit $ExitCode
