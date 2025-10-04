import datetime
import math

###########
def _validar_nombre(nombre: str) -> bool:
    return isinstance(nombre, str) and nombre.strip()
def _validar_positivo(valor: float) -> bool:
    return isinstance(valor, (int, float)) and valor > 0

##############
class CuerpoCeleste:
    def __init__(self, idCeleste: int, nombre: str, masaKg: float):
        if not _validar_nombre(nombre):
            raise ValueError("El nombre no puede ser una cadena vacía.")
        if not _validar_positivo(masaKg):
            raise ValueError("La masa debe ser un número mayor a 0.")
        
        self._idCeleste = idCeleste
        self._nombre = nombre
        self._masaKg = masaKg
        self._historialEventos = []
        self._fechaUltimaActualizacionMasa = datetime.datetime.now()
        self._numeroModificaciones = 0
        self._registrarEvento("Creación", "N/A", f"'{self.nombre}' creado con masa {self.masaKg:.2e} kg")

    @property
    def idCeleste(self) -> int: return self._idCeleste
    @property
    def nombre(self) -> str: return self._nombre
    @property
    def masaKg(self) -> float: return self._masaKg
    @property
    def historialEventos(self) -> list: return self._historialEventos.copy()
    @property
    def fechaUltimaActualizacionMasa(self) -> datetime: return self._fechaUltimaActualizacionMasa
    @property
    def numeroModificaciones(self) -> int: return self._numeroModificaciones

    def _registrarEvento(self, campo: str, valorAnterior, valorNuevo):
        self._historialEventos.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "campoModificado": campo, "valorAnterior": valorAnterior, "valorNuevo": valorNuevo
        })

    def actualizarNombre(self, nuevoNombre: str):
        if not _validar_nombre(nuevoNombre):
            print("Nombre es inválido")
            return
        
        valorAnterior = self._nombre
        self._nombre = nuevoNombre
        self._numeroModificaciones += 1
        self._registrarEvento("nombre", valorAnterior, self._nombre)
        print(f"Nombre actualizado a '{self._nombre}'")

    def actualizarMasa(self, nuevaMasa: float):
        if not _validar_positivo(nuevaMasa):
            print(f"La masa '{nuevaMasa}' es inválida")
            return
        
        valorAnterior = self._masaKg
        self._masaKg = nuevaMasa
        self._fechaUltimaActualizacionMasa = datetime.datetime.now()
        self._numeroModificaciones += 1
        self._registrarEvento("masaKg", f"{valorAnterior:.2e}", f"{self._masaKg:.2e}")
        print(f"Masa de '{self.nombre}' actualizada a {self._masaKg:.2e} kg")

    def consultarFicha(self):
        print(f"  Planeta: {self.nombre} | ID: {self.idCeleste} | Masa: {self.masaKg:.2e} kg")
        print(f"  Última modificación de masa: {self.fechaUltimaActualizacionMasa.strftime('%Y-%m-%d')} | Total modificaciones: {self.numeroModificaciones}")


###############
class Planeta(CuerpoCeleste):
    def __init__(self, idCeleste: int, nombre: str, masaKg: float, radioKm: float, distanciaSolKm: float):
        super().__init__(idCeleste, nombre, masaKg)
        if not _validar_positivo(radioKm):
            raise ValueError("El radio debe ser mayor a 0")
        if not _validar_positivo(distanciaSolKm):
            raise ValueError("La distancia al sol debe ser mayor a 0")
            
        self._radioKm = radioKm
        self._distanciaSolKm = distanciaSolKm

    @property
    def radioKm(self) -> float: return self._radioKm
    @property
    def distanciaSolKm(self) -> float: return self._distanciaSolKm

    def actualizarRadio(self, nuevoRadio: float):
        if not _validar_positivo(nuevoRadio):
            print("Radio inválido")
            return
        valorAnterior = self._radioKm
        self._radioKm = nuevoRadio
        self._numeroModificaciones += 1
        self._registrarEvento("radioKm", valorAnterior, self._radioKm)
        print(f"Radio de planeta '{self.nombre}' actualizado a {self._radioKm} km")

    def actualizarDistanciaSol(self, nuevaDistancia: float):
        if not _validar_positivo(nuevaDistancia):
            print("Distancia al sol inválida")
            return
        valorAnterior = self._distanciaSolKm
        self._distanciaSolKm = nuevaDistancia
        self._numeroModificaciones += 1
        self._registrarEvento("distanciaSolKm", valorAnterior, self._distanciaSolKm)
        print(f"Distancia al sol de '{self.nombre}' actualizada a {self._distanciaSolKm} km")

    def calcularDensidad(self) -> float | None:
        volumen = (4/3) * math.pi * (self.radioKm ** 3)
        return self.masaKg / volumen if volumen > 0 else None

    def compararDistancia(self, otroPlaneta):
        if not isinstance(otroPlaneta, Planeta):
            print(f"Debes comparar con otro planeta")
            return

        if self.distanciaSolKm < otroPlaneta.distanciaSolKm:
            print(f"{self.nombre} está más cerca del sol que {otroPlaneta.nombre}")
        elif self.distanciaSolKm > otroPlaneta.distanciaSolKm:
            print(f"{otroPlaneta.nombre} está más cerca del sol que {self.nombre}")
        else:
            print(f"Ambos planetas están a la misma distancia del sol")