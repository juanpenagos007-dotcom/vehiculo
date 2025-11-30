from vehiculo import vehiculo

class vehiculodeportivo(vehiculo): 
    def __init__(self,matricula:str,marca:str,modelo:str,cilindrada:int):
        super().__init__(matricula, marca, modelo)
        self._cilindrada = cilindrada
    
    def get_cilindrada(self) -> int:
        return self._cilindrada
    
    def mostrar_datos(self) -> str:
        return (super().mostrar_datos() + 
                f"\n Cilindrada:  {self._cilindrada}")