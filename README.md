# SauceDemo QA Automation

Suite de pruebas automatizadas de interfaz para [SauceDemo](https://www.saucedemo.com/), desarrollada con Python, pytest y Selenium WebDriver. La suite organiza las interacciones con la aplicación mediante Page Object Model (POM), utiliza datos externos y genera reportes y capturas de pantalla.

**Autora:** Jesica Urey

## Requisitos

- Python 3.12 o posterior.
- Google Chrome.
- Acceso a internet para abrir SauceDemo y permitir que Selenium Manager obtenga el controlador del navegador.

## Instalación

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

## Ejecución

Ejecutar toda la suite:

```powershell
py -m pytest
```

Ejecutar un grupo o caso específico:

```powershell
py -m pytest -m ui
py -m pytest tests/test_checkout.py
```

El reporte HTML se genera en `reports/latest-report.html`. Si falla una prueba UI, la suite guarda una captura en `reports/screens/` y la adjunta al reporte. Los eventos se registran en `logs/automation.log`.

## Estructura

```text
.
├── .github/workflows/ci.yml
├── data/
│   ├── login.csv
│   └── products.json
├── pages/                 # Page Objects de login, inventario, carrito y checkout
├── tests/                 # Casos de prueba UI
├── utils/                 # Driver, lectura de datos y logging
├── reports/               # Reporte HTML y capturas generadas
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Cobertura

- Inicio de sesión válido, credenciales incorrectas y usuario bloqueado.
- Productos y precios del inventario.
- Agregar y quitar productos del carrito y volver al inventario.
- Validación de campos y compra completa en checkout, incluyendo subtotal, impuestos y total.

Las pruebas actuales son de UI. No se agregaron pruebas contra APIs de terceros: el proyecto bajo prueba no expone una API pública estable como parte de estos flujos.

## Integración continua

GitHub Actions ejecuta las pruebas en cada `push` y `pull_request`. En CI, Chrome corre en modo headless y el reporte, los logs y las capturas se publican como artifacts, incluso si alguna prueba falla.
