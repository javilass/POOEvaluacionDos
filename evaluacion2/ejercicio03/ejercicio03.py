import datetime



def _validar_nombre(nombre: str) -> bool:
    return isinstance(nombre, str) and nombre.strip()
def _validar_duracion(duracion: int, min_duracion: int) -> bool:
    return isinstance(duracion, int) and duracion >= min_duracion
def _validar_distancia(distancia: float) -> bool:
    return isinstance(distancia, (int, float)) and distancia > 0


class Actividad:
    duracion_minima = 1 

    def __init__(self, idActividad: int, nombre: str, duracionMin: int):
        if not _validar_nombre(nombre):
            raise ValueError("Debes ingresar una actividad")
        if not _validar_duracion(duracionMin, self.duracion_minima):
            raise ValueError(f"La duración no puede ser menor a {self.duracion_minima} minuto")
        
        self._idActividad = idActividad
        self._nombre = nombre
        self._duracionMin = duracionMin
        self._historialEventos = []
        self._registrarEvento("Creación", "N/A", f"'{self._nombre}' de {self._duracionMin} min.")

# GETTERS:
    @property
    def idActividad(self) -> int: return self._idActividad
    @property
    def nombre(self) -> str: return self._nombre
    @property
    def duracionMin(self) -> int: return self._duracionMin
    @property
    def historialEventos(self) -> list: return self._historialEventos.copy()

    def _registrarEvento(self, campo: str, valorAnterior, valorNuevo):
        self._historialEventos.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "campoModificado": campo, "valorAnterior": valorAnterior, "valorNuevo": valorNuevo
        })

    def actualizarNombre(self, nuevoNombre: str):
        if not _validar_nombre(nuevoNombre):
            print("El nombre no es válido")
            return
        
        valorAnterior = self._nombre
        self._nombre = nuevoNombre
        self._registrarEvento("nombre", valorAnterior, self._nombre)
        print(f"Nuevo nombre: '{self._nombre}'")

    def actualizarDuracion(self, nuevaDuracion: int):
        if not _validar_duracion(nuevaDuracion, self.duracion_minima):
            print(f"La duración '{nuevaDuracion}' no es válida")
            return
        
        valorAnterior = self._duracionMin
        self._duracionMin = nuevaDuracion
        self._registrarEvento("duracionMin", valorAnterior, self._duracionMin)
        print(f"Duración de '{self._nombre}' actualizada a {self._duracionMin} min.")

class Carrera(Actividad):
    def __init__(self, idActividad: int, nombre: str, duracionMin: int):
        super().__init__(idActividad, nombre, duracionMin)
        self._distanciaKm = 0
        self._eventosRegistro = []

    @property
    def distanciaKm(self) -> float: return self._distanciaKm
    @property
    def eventosRegistro(self) -> list: return self._eventosRegistro.copy()
    
    def _registrarEventoCarrera(self, distancia: float):
        self._eventosRegistro.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "distanciaRegistrada": distancia, "duracionAlMomento": self.duracionMin
        })

    def registrarDistancia(self, distancia: float):
        if not _validar_distancia(distancia):
            print("La distancia no puede ser negativa")
            return
            
        self._distanciaKm = distancia
        self._registrarEventoCarrera(distancia)
        print(f"Distancia: {self._distanciaKm} km registrada para '{self.nombre}'")

    def calcularRitmo(self) -> float | None:
        if self._distanciaKm <= 0:
            print("Debes registrar una distancia")
            return None
            
        ritmo = self.duracionMin / self._distanciaKm
        return round(ritmo, 2)