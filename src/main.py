"""Sistema de Turnos - implementacion minima (Hello baseline)."""


class SistemaTurnos:
    def __init__(self, prefijo="T"):
        self.prefijo = prefijo
        self._contador = 0
        self._cola = []
        self._turno_actual = None

    def generar_turno(self):
        self._contador += 1
        turno = f"{self.prefijo}-{self._contador:03d}"
        self._cola.append(turno)
        return turno

    def turno_actual(self):
        return self._turno_actual

    def avanzar_turno(self):
        if self._cola:
            self._turno_actual = self._cola.pop(0)
        return self._turno_actual

    def turnos_pendientes(self):
        return len(self._cola)


def main():
    print("Hello baseline - Sistema de Turnos v1.0")
    sistema = SistemaTurnos()
    turno = sistema.generar_turno()
    print(f"Turno generado: {turno}")


if __name__ == "__main__":
    main()
