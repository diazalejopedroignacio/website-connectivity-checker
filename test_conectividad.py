import unittest

from unittest.mock import patch
from urllib.error import HTTPError, URLError
from main import comprobar_conectividad, normalizar_url, validar_url


class TestNormalizarURL(unittest.TestCase):

    def test_sin_protocolo(self):
        self.assertEqual(normalizar_url("google.com"), "https://google.com")

    def test_con_https(self):
        self.assertEqual(normalizar_url("https://google.com"), "https://google.com")

    def test_con_http(self):
        self.assertEqual(normalizar_url("http://google.com"), "http://google.com")

    def test_con_espacios(self):
        self.assertEqual(normalizar_url("  google.com  "), "https://google.com")

    def test_url_vacia(self):
        self.assertEqual(normalizar_url(""), "")


class TestValidarURL(unittest.TestCase):

    def test_url_valida(self):
        self.assertIsNone(validar_url("https://google.com"))

    def test_url_vacia(self):
        self.assertIsNotNone(validar_url(""))

    def test_sin_dominio(self):
        self.assertIsNotNone(validar_url("https://"))

    def test_dominio_invalido(self):
        self.assertIsNotNone(validar_url("https://hola"))

    def test_protocolo_invalido(self):
        self.assertIsNotNone(validar_url("ftp://google.com"))

    def test_dominio_con_espacios(self):
        self.assertIsNotNone(validar_url("https://goo gle.com"))

    def test_puerto_invalido(self):
        self.assertIsNotNone(validar_url("https://google.com:99999"))


class TestComprobarConectividad(unittest.TestCase):

    @patch("main.urlopen")
    def test_conexion_correcta(self, mock_urlopen):
        respuesta = mock_urlopen.return_value.__enter__.return_value
        respuesta.getcode.return_value = 200

        resultado = comprobar_conectividad("https://google.com")

        self.assertTrue(resultado["exito"])
        self.assertEqual(resultado["codigo_http"], 200)
        self.assertIsNotNone(resultado["tiempo_respuesta"])

    @patch("main.urlopen")
    def test_respuesta_204(self, mock_urlopen):
        respuesta = mock_urlopen.return_value.__enter__.return_value
        respuesta.getcode.return_value = 204

        resultado = comprobar_conectividad("https://example.com")

        self.assertFalse(resultado["exito"])
        self.assertEqual(resultado["codigo_http"], 204)
        self.assertIsNotNone(resultado["tiempo_respuesta"])

    @patch("main.urlopen")
    def test_error_http(self, mock_urlopen):
        mock_urlopen.side_effect = HTTPError(
            "https://ejemplo.com", 404, "Not Found", None, None
        )

        resultado = comprobar_conectividad("https://ejemplo.com")

        self.assertFalse(resultado["exito"])
        self.assertEqual(resultado["codigo_http"], 404)
        self.assertIsNone(resultado["tiempo_respuesta"])

    @patch("main.urlopen")
    def test_error_conexion(self, mock_urlopen):
        mock_urlopen.side_effect = URLError("Sin conexión")

        resultado = comprobar_conectividad("https://ejemplo.com")

        self.assertFalse(resultado["exito"])
        self.assertIsNone(resultado["codigo_http"])

    @patch("main.urlopen")
    def test_timeout(self, mock_urlopen):
        mock_urlopen.side_effect = TimeoutError()

        resultado = comprobar_conectividad("https://ejemplo.com")

        self.assertFalse(resultado["exito"])
        self.assertIsNone(resultado["codigo_http"])

    @patch("main.urlopen")
    def test_error_formato(self, mock_urlopen):
        mock_urlopen.side_effect = ValueError()

        resultado = comprobar_conectividad("url-invalida")

        self.assertFalse(resultado["exito"])
        self.assertIsNone(resultado["codigo_http"])


if __name__ == "__main__":
    unittest.main()
