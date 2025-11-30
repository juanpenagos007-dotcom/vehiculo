from vehiculo import vehiculo
from vehiculoturismo import vehiculoturismo
from vehiculodeportivo import vehiculodeportivo
from vehiculofurgoneta import vehiculofurgoneta

def main():
    print("=== Ejercicio 1 ===\n")

   
    vehiculos = [
        vehiculo("GH67", "Ferrari", "A89"),
        vehiculoturismo("78HJ", "Audi", "P14", 4),
        vehiculodeportivo("BM3GTR", "BMW", "M3 GTR", 3246),
        vehiculofurgoneta("LK45", "Mercedes", "Sprinter", 1500)
    ]

   
    titulos = [
        "Datos clase Padre",
        "Datos clase Vehículo Turismo",
        "Datos clase Vehículo Deportivo",
        "Datos clase Vehículo Furgoneta"
    ]


    for titulo, v in zip(titulos, vehiculos):
        print(f"{titulo}:")
        print(v.mostrar_datos(), "\n")

if __name__ == "__main__":
    main()
