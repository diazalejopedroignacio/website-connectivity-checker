from urllib.parse import urlparse
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from time import perf_counter

TIMEOUT = 5
COMANDO_SALIDA = "salir"
PROTOCOLOS_PERMITIDOS = ("http", "https")
PREFIJOS_PERMITIDOS = ("http://", "https://")


def normalizar_url(url: str) -> str:
    """Prepara la URL añadiendo HTTPS si es necesario."""
    url = url.strip()

    if not url:
        return url

    if not url.startswith(PREFIJOS_PERMITIDOS):
        return "https://" + url

    return url


def validar_url(url: str) -> str | None:
    """Devuelve un mensaje de error o None si la URL supera la validación básica."""
    if not url:
        return "No has introducido ninguna URL."

    try:
        resultado = urlparse(url)

        if resultado.scheme not in PROTOCOLOS_PERMITIDOS:
            return "El protocolo debe ser HTTP o HTTPS."

        if not resultado.hostname:
            return "La URL debe contener un nombre de dominio."

        if "." not in resultado.hostname:
            return "Introduce un dominio válido, por ejemplo, google.com."

        if any(caracter.isspace() for caracter in resultado.netloc):
            return "El dominio no puede contener espacios."

        # Comprueba que el puerto, si existe, sea válido.
        resultado.port

    except ValueError:
        return "El formato de la URL no es válido."

    return None


def comprobar_conectividad(url: str) -> dict:
    """Realiza una petición HTTP y devuelve sus resultados."""
    try:
        inicio = perf_counter()

        with urlopen(url, timeout=TIMEOUT) as respuesta:
            fin = perf_counter()
            duracion = (fin - inicio) * 1000
            codigo = respuesta.getcode()
            exito = codigo == 200

            return {
                "exito": exito,
                "codigo_http": codigo,
                "tiempo_respuesta": duracion,
                "mensaje": (
                    "Página accesible."
                    if exito
                    else f"Se esperaba HTTP 200 y se recibió {codigo}."
                ),
            }

    except HTTPError as e:
        codigo = e.code
        e.close()

        return {
            "exito": False,
            "codigo_http": codigo,
            "tiempo_respuesta": None,
            "mensaje": f"Error HTTP: {codigo}",
        }

    except URLError as e:
        return {
            "exito": False,
            "codigo_http": None,
            "tiempo_respuesta": None,
            "mensaje": f"Error de conexión: {e.reason}",
        }

    except TimeoutError:
        return {
            "exito": False,
            "codigo_http": None,
            "tiempo_respuesta": None,
            "mensaje": "Se ha agotado el tiempo de espera.",
        }

    except ValueError:
        return {
            "exito": False,
            "codigo_http": None,
            "tiempo_respuesta": None,
            "mensaje": "El formato de la URL no es válido.",
        }


def main() -> None:
    """Gestiona la interacción con el usuario desde la consola."""
    print("====== COMPROBADOR DE CONECTIVIDAD WEB ======")

    while True:
        url = input(f"Introduce una URL ('{COMANDO_SALIDA}' para cerrar): ").strip()

        if url.lower() == COMANDO_SALIDA:
            print("Gracias por utilizar el comprobador de conectividad web.")
            break

        url_normalizada = normalizar_url(url)
        validacion = validar_url(url_normalizada)

        if validacion is not None:
            print(validacion)
            continue

        print(f"URL introducida: {url}")

        if url != url_normalizada:
            print(f"URL normalizada: {url_normalizada}")

        resultado = comprobar_conectividad(url_normalizada)

        print(resultado["mensaje"])

        if resultado["codigo_http"] is not None:
            print(f"Código HTTP: {resultado['codigo_http']}")

        if resultado["tiempo_respuesta"] is not None:
            print(f"Tiempo de respuesta: " f"{resultado['tiempo_respuesta']:.2f} ms")


if __name__ == "__main__":
    main()
