from vehiculo import vehiculo

class vehiculoturismo(vehiculo):
    def __init__(self, matricula: str, marca: str, modelo: str, numero_puertas: int):
        super().__init__(matricula, marca, modelo)
        self._numero_puertas = numero_puertas

    def get_numero_puertas(self) -> int:
        return self._numero_puertas

    def mostrar_datos(self) -> str:
        return (super().mostrar_datos() + 
                f"\n Número de puertas: {self._numero_puertas}")