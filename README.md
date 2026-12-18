# 🌐 Website Connectivity Checker

**English** | [Español](README.es.md)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue)
![Tests](https://img.shields.io/badge/Tests-18%20passed-brightgreen)
![Version](https://img.shields.io/badge/Version-2.0-blue)

Check a web address from a Tkinter window or the terminal. Both interfaces use the same Python functions to validate the URL, send an HTTP request and report the status code and response time. The application displays messages in Spanish.

## Screenshots

### Successful check

![Successful check showing the HTTP status and response time](screenshots/success.png)

| HTTP error | Connection error |
| --- | --- |
| ![HTTP error with a status code](screenshots/http_error.png) | ![Connection failure without a status code](screenshots/connection_error.png) |

## Features

- Check a URL from the desktop or command line.
- Add HTTPS automatically to bare domains.
- Validate the hostname and port before sending a request.
- Display the HTTP status code and response time in milliseconds.
- Distinguish HTTP errors from connection failures.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Shared application logic |
| Tkinter | Desktop interface |
| `urllib.parse` | URL parsing |
| `urllib.request` · `urllib.error` | HTTP requests and error handling |
| `time.perf_counter` | Response timing |
| `unittest` · `unittest.mock` | Automated tests with simulated responses |

## Installation

Use **Python 3.10 or later**. The project uses only the Python standard library. The desktop interface also needs Tkinter and a graphical display.

From the project directory, optionally create a virtual environment.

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

If your system uses `python3`, substitute it for `python`. On Ubuntu or Debian with the system Python, install missing Tkinter support with `sudo apt install python3-tk`. You can check it by running `python3 -m tkinter`.

## Usage

### Graphical interface

```bash
python gui.py
```

Enter `example.com` and click **Comprobar conexión**. Use **Limpiar** to reset the form.

### Command-line interface

```bash
python main.py
```

Enter `example.com` and press Enter. Type `salir` to quit.

### Reading the results

The checker trims surrounding whitespace and adds `https://` when you enter a bare domain. It checks the hostname and port before sending a request. Use a dotted hostname such as `example.com`. The current validator rejects `localhost`.

| Result | Interpretation |
| --- | --- |
| HTTP 200 | The requested page passed the check. |
| HTTP 204 | The server successfully returned no content. This project uses a strict HTTP 200 rule, so 204 does not pass. |
| HTTP 404 | The server responded but could not find the requested resource. Other pages may still work. |
| Connection error | The checker received no HTTP status. Possible causes include a DNS failure or a timeout. |

The checker passes a five-second timeout to `urlopen()`. It uses `perf_counter()` to measure the time until the response opens, including redirects followed by `urllib`. This excludes downloading the full page and rendering it in a browser. The desktop window may pause while the request runs.

## Automated testing

```bash
python -m unittest discover -v
```

The 18 tests in `test_conectividad.py` cover URL normalization, validation, HTTP responses and connection failures. They use `unittest.mock` to simulate network calls, so the suite runs offline.

| Test group | Tests |
| --- | ---: |
| `TestNormalizarURL` | 5 |
| `TestValidarURL` | 7 |
| `TestComprobarConectividad` | 6 |
| **Total** | **18** |

### Test results

```text
Ran 18 tests in 0.003s

OK
```

## Project structure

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

- `main.py` contains the shared checking logic and the terminal interface.
- `gui.py` connects the Tkinter controls to the shared functions.
- `test_conectividad.py` contains the unit tests.
- `screenshots/` contains the images used by both READMEs.

## Privacy

The application sends a request to the address you enter and may follow redirects. It keeps no local history. Avoid URLs containing passwords or private tokens, especially when sharing screenshots.

## Limitations

Each check covers one URL at one point in time. A page can return HTTP 200 even if a form or script fails in the browser. Both interfaces currently use Spanish.

## Learning objectives

- Reuse the same Python functions across two interfaces.
- Interpret status codes and handle network exceptions.
- Connect Tkinter events to application logic.
- Simulate HTTP responses to write repeatable tests.

---

Developed by [Pedro Ignacio Díaz-Alejo](https://github.com/diazalejopedroignacio) as a Python portfolio project.
