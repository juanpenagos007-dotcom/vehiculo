from vehiculo import vehiculo

class vehiculofurgoneta(vehiculo):
    def __init__(self,matricula:str,marca:str,modelo:str,carga:int):
        super().__init__(matricula,marca,modelo)
        self._carga = carga
    
    def get_carga(self) -> int:
        return self._carga
    
    def mostrar_datos(self) -> str:
        return (super().mostrar_datos() + 
                f"\n Capacidad de cargar: {self._carga}")