# Permite calcular el área de una figura circular

from dataclasses import dataclass
import math


@dataclass
class FiguraCircular:
    radio: float
    activa: bool = True

    def obtener_area(self) -> float:
        """Calcula el área del círculo."""
        if self.activa:
            return math.pi * self.radio ** 2
        return 0.0
