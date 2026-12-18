# 🌐 Comprobador de conectividad web

[English](README.md) | **Español**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue)
![Tests](https://img.shields.io/badge/Tests-18%20superadas-brightgreen)
![Version](https://img.shields.io/badge/Versión-2.0-blue)

Comprueba una dirección web desde una ventana de Tkinter o desde la terminal. Ambas interfaces utilizan las mismas funciones de Python para validar la URL, enviar una petición HTTP y mostrar el código de estado y el tiempo de respuesta.

## Capturas de pantalla

### Conexión correcta

![Comprobación correcta con el código HTTP y el tiempo de respuesta](screenshots/success.png)

| Error HTTP | Error de conexión |
| --- | --- |
| ![Error HTTP con código de estado](screenshots/http_error.png) | ![Fallo de conexión sin código de estado](screenshots/connection_error.png) |

## Funcionalidades

- Comprobar una URL desde el escritorio o la terminal.
- Añadir HTTPS automáticamente al introducir solo el dominio.
- Validar el nombre del servidor y el puerto antes de enviar la petición.
- Mostrar el código HTTP y el tiempo de respuesta en milisegundos.
- Distinguir los errores HTTP de los fallos de conexión.

## Tecnologías

| Tecnología | Uso |
| --- | --- |
| Python | Lógica común a ambas interfaces |
| Tkinter | Interfaz gráfica |
| `urllib.parse` | Análisis de URL |
| `urllib.request` · `urllib.error` | Peticiones HTTP y gestión de errores |
| `time.perf_counter` | Medición del tiempo de respuesta |
| `unittest` · `unittest.mock` | Pruebas automatizadas con respuestas simuladas |

## Instalación

Necesitas **Python 3.10 o superior**. El proyecto utiliza únicamente la biblioteca estándar de Python. La aplicación de escritorio también requiere Tkinter y un entorno gráfico.

Desde la carpeta del proyecto puedes crear un entorno virtual opcional.

```bash
python -m venv .venv
```

**Linux / macOS / WSL**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

Si tu sistema utiliza `python3`, úsalo en lugar de `python`. En Ubuntu o Debian, si utilizas el Python del sistema y te falta Tkinter, puedes instalarlo con `sudo apt install python3-tk`. Para comprobar que funciona, ejecuta `python3 -m tkinter`.

## Uso

### Interfaz gráfica

```bash
python gui.py
```

Escribe `example.com` y pulsa **Comprobar conexión**. Usa **Limpiar** para restablecer el formulario.

### Interfaz de consola

```bash
python main.py
```

Escribe `example.com` y pulsa Intro. Para cerrar el programa, escribe `salir`.

### Cómo interpretar los resultados

El programa elimina los espacios de los extremos y añade `https://` cuando escribes solo el dominio. Antes de enviar la petición, comprueba el nombre del servidor y el puerto. Utiliza un dominio con al menos un punto, como `example.com`. La validación actual rechaza `localhost`.

| Resultado | Interpretación |
| --- | --- |
| HTTP 200 | La página solicitada supera la comprobación. |
| HTTP 204 | El servidor ha procesado la petición correctamente y ha respondido sin contenido. El proyecto exige un HTTP 200 para dar la comprobación por superada. |
| HTTP 404 | El servidor ha respondido, pero no ha encontrado el recurso solicitado. Otras páginas del sitio pueden seguir funcionando. |
| Error de conexión | El programa no ha recibido un código HTTP. Puede deberse a un fallo de DNS o a que se haya agotado el tiempo de espera. |

El programa configura un tiempo de espera de cinco segundos en `urlopen()`. Con `perf_counter()` mide cuánto tarda en abrirse la respuesta, incluidas las redirecciones que sigue `urllib`. La medición excluye la descarga completa de la página y su visualización en el navegador. La ventana puede dejar de responder brevemente mientras se realiza la petición.

## Pruebas automatizadas

```bash
python -m unittest discover -v
```

Las 18 pruebas de `test_conectividad.py` cubren la normalización y validación de URL, las respuestas HTTP y los fallos de conexión. Utilizan `unittest.mock` para simular las peticiones de red, por lo que puedes ejecutarlas sin conexión a internet.

| Grupo de pruebas | Pruebas |
| --- | ---: |
| `TestNormalizarURL` | 5 |
| `TestValidarURL` | 7 |
| `TestComprobarConectividad` | 6 |
| **Total** | **18** |

### Resultados de las pruebas

```text
Ran 18 tests in 0.003s

OK
```

## Estructura del proyecto

```text
comprobador_conectividad_web/
├── screenshots/
│   ├── success.png
│   ├── http_error.png
│   └── connection_error.png
├── main.py
├── gui.py
├── test_conectividad.py
├── .gitignore
├── README.md
└── README.es.md
```

- `main.py` contiene la lógica de comprobación y la interfaz de consola.
- `gui.py` conecta los controles de Tkinter con las funciones compartidas.
- `test_conectividad.py` contiene las pruebas unitarias.
- `screenshots/` contiene las capturas que utilizan ambos README.

## Privacidad

La aplicación envía una petición a la dirección que introduces y puede seguir redirecciones. No guarda un historial local. Evita las URL con contraseñas o tokens privados, especialmente si vas a compartir capturas.

## Limitaciones

Cada comprobación evalúa una URL en un momento concreto. Una página puede devolver HTTP 200 aunque un formulario o un script falle en el navegador. Ambas interfaces están en español.

## Objetivos de aprendizaje

- Reutilizar las mismas funciones de Python en dos interfaces.
- Interpretar códigos de estado y gestionar excepciones de red.
- Conectar los eventos de Tkinter con la lógica del programa.
- Simular respuestas HTTP para escribir pruebas reproducibles.

---

Proyecto de Python desarrollado por [Pedro Ignacio Díaz-Alejo](https://github.com/diazalejopedroignacio) para su portfolio.
