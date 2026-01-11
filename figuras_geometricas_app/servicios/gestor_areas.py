"""
Servicio Gestor de Áreas

Coordina el cálculo de áreas de figuras geométricas.
"""

from modelos.figura_rectangular import FiguraRectangular
from modelos.figura_circular import FiguraCircular


class GestorAreas:
    def area_rectangular(self, ancho: float, alto: float) -> float:
        figura = FiguraRectangular(ancho, alto)
        return figura.obtener_area()

    def area_circular(self, radio: float) -> float:
        figura = FiguraCircular(radio)
        return figura.obtener_area()