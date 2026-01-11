"""
Modelo Figura Rectangular

Contiene la información necesaria para calcular
el área de una figura rectangular.
"""

from dataclasses import dataclass


@dataclass
class FiguraRectangular:
    ancho: float
    alto: float
    activa: bool = True

    def obtener_area(self) -> float:
        """Devuelve el área si la figura es válida."""
        if self.activa:
            return self.ancho * self.alto
        return 0.0