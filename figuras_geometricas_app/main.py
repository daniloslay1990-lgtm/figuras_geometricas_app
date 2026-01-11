"""Programa: Cálculo de Áreas Geométricas"""
# Este programa calcula el área de lasfiguras básicas utilizando POO


from servicios.gestor_areas import GestorAreas


def main() -> None:
    gestor = GestorAreas()

    # Valores de prueba
    ancho_figura: float = 8.0
    alto_figura: float = 8.0
    radio_figura: float = 5.0

    # Cálculos
    area_rectangular = gestor.area_rectangular(ancho_figura, alto_figura)
    area_circular = gestor.area_circular(radio_figura)

    # Salida
    print("=== RESULTADOS DEL CÁLCULO ===")
    print(f"Área de la figura rectangular: {area_rectangular:.2f}")
    print(f"Área de la figura circular: {area_circular:.2f}")


if __name__ == "__main__":
    main()