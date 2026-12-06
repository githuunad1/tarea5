"""Pruebas funcionales para los tres módulos integrados."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import menu
from modulos.bombeo import evaluar_nivel, simular_bombeo
from modulos.frecuencia import validar_frecuencia_red
from modulos.registros import POWER_SDM, buscar_registro, consultar_registros


class PruebasIntegracion(unittest.TestCase):
    def test_bombeo_critico(self):
        for nivel in (0, 100, -1, 101, float("nan")):
            self.assertTrue(evaluar_nivel(nivel)[0].startswith("ERROR"))

    def test_bombeo_operativo(self):
        for nivel, siguiente in ((12, 17), (15, 17), (50, 52),
                                 (85, 87), (90, 86)):
            self.assertEqual(evaluar_nivel(nivel)[1], siguiente)

    def test_bombeo_limite(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            simular_bombeo()
        self.assertEqual(salida.getvalue().count("Muestreo"), 15)
        self.assertIn("Fin seguro", salida.getvalue())

    def test_bombeo_interrupcion(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            simular_bombeo(100)
        self.assertEqual(salida.getvalue().count("Muestreo"), 1)

    def test_registros(self):
        for direccion, umbral in (("0x00", 250), ("0x06", 100),
                                  ("0x46", 52)):
            registro = buscar_registro(direccion)[1]
            self.assertEqual(registro["alarm_threshold"], umbral)
            self.assertEqual(registro["data_format"], "Float32")
        self.assertEqual(len(POWER_SDM), 3)

    def test_registro_nombre(self):
        self.assertEqual(buscar_registro("Frecuencia de red")[0], "0x46")

    def test_registro_ausente(self):
        self.assertEqual(buscar_registro("0x99"), (None, None))

    def test_limite_intentos(self):
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["x", "y", "z"]):
            with redirect_stdout(salida):
                consultar_registros()
        self.assertIn("(3/3)", salida.getvalue())

    def test_frecuencia_limites(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            resultado = validar_frecuencia_red(
                [59.4, 59.5, 60.0, 60.5, 60.6]
            )
        self.assertTrue(resultado)
        self.assertEqual(salida.getvalue().count("DESFASE"), 2)

    def test_frecuencia_4000(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            self.assertTrue(validar_frecuencia_red([60.0] * 4000))
        self.assertEqual(salida.getvalue(), "")

    def test_menu(self):
        salida = io.StringIO()
        entradas = ["1", "12", "2", "0x06", "3", "", "0"]
        with patch("builtins.input", side_effect=entradas):
            with redirect_stdout(salida):
                menu()
        for texto in ("Bomba encendida", "100.0 A", "DESFASE",
                      "Fin del programa"):
            self.assertIn(texto, salida.getvalue())


if __name__ == "__main__":
    unittest.main()
