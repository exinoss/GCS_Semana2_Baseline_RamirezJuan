"""Pruebas basicas del Sistema de Turnos (placeholder)."""

import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from main import SistemaTurnos


class TestSistemaTurnos(unittest.TestCase):
    def test_generar_turno(self):
        sistema = SistemaTurnos()
        turno = sistema.generar_turno()
        self.assertEqual(turno, "T-001")

    def test_avanzar_turno(self):
        sistema = SistemaTurnos()
        sistema.generar_turno()
        actual = sistema.avanzar_turno()
        self.assertEqual(actual, "T-001")

    def test_turnos_pendientes(self):
        sistema = SistemaTurnos()
        sistema.generar_turno()
        sistema.generar_turno()
        self.assertEqual(sistema.turnos_pendientes(), 2)


if __name__ == "__main__":
    unittest.main()
