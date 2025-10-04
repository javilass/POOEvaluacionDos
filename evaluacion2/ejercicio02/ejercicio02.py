import datetime

class Publicacion:
    def __init__(self, idPublicacion: int, titulo: str, anio: int):
        if not (isinstance(anio, int) and anio >= 1450):
            raise ValueError("El año no puede ser inferior a 1450")
        if not (isinstance(titulo, str) and titulo):
            raise ValueError("Debe existir un título.")
        
        self._idPublicacion = idPublicacion
        self._titulo = titulo
        self._anio = anio
        self._historialEventos = []
        self._registrarEvento("Creación", "N/A", f"'{self._titulo}' ({self._anio})")

    # Getters
    @property
    def idPublicacion(self) -> int:
        return self._idPublicacion
    @property
    def titulo(self) -> str:
        return self._titulo
    @property
    def anio(self) -> int:
        return self._anio
    @property
    def historialEventos(self) -> list:
        return self._historialEventos.copy()

    # Método Privado
    def _registrarEvento(self, campo: str, valorAnterior, valorNuevo):
        evento = {
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "campoModificado": campo,
            "valorAnterior": valorAnterior,
            "valorNuevo": valorNuevo
        }
        self._historialEventos.append(evento)

    # Operaciones
    def actualizarTitulo(self, nuevoTitulo: str):
        if not (isinstance(nuevoTitulo, str) and nuevoTitulo):
            print("El nuevo título debe tener un nombre")
            return
        
        valorAnterior = self._titulo
        self._titulo = nuevoTitulo
        self._registrarEvento("titulo", valorAnterior, self._titulo)
        print(f"Título actualizado a: '{self._titulo}'")

    def actualizarAnio(self, nuevoAnio: int):
        if not (isinstance(nuevoAnio, int) and nuevoAnio >= 1450):
            print(f"El año '{nuevoAnio}' no es válido. Debe ser superior a 1450")
            return
        
        valorAnterior = self._anio
        self._anio = nuevoAnio
        self._registrarEvento("anio", valorAnterior, self._anio)
        print(f"Año actualizado a: {self._anio}")



class Libro(Publicacion):
    def __init__(self, idPublicacion: int, titulo: str, anio: int, paginasTotales: int):
        super().__init__(idPublicacion, titulo, anio)
        
        if not (isinstance(paginasTotales, int) and paginasTotales > 0):
            raise ValueError("El número de páginas totales debe ser mayor que 0")

        self._paginasTotales = paginasTotales # No se puede cambiar
        self._paginasLeidas = 0 # Inicia en 0
        self._eventosLectura = []

    # Getters
    @property
    def paginasTotales(self) -> int:
        return self._paginasTotales
    @property
    def paginasLeidas(self) -> int:
        return self._paginasLeidas
    @property
    def eventosLectura(self) -> list:
        return self._eventosLectura.copy()

    # Método Privado
    def _registrarEventoLectura(self, paginasLeidasEnSesion: int, acumuladoActual: int):
        evento = {
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "paginasLeidas": paginasLeidasEnSesion,
            "acumulado": acumuladoActual
        }
        self._eventosLectura.append(evento)

    # Operaciones
    def leer(self, paginas: int):
        if not (isinstance(paginas, int) and paginas > 0):
            print("Error: El número de páginas a leer debe ser un entero positivo.")
            return
        
        if self._paginasLeidas + paginas > self._paginasTotales:
            paginasRestantes = self._paginasTotales - self._paginasLeidas
            print(f"No puedes leer {paginas} páginas. Te quedan {paginasRestantes} páginas")
            return

        self._paginasLeidas += paginas
        self._registrarEventoLectura(paginas, self._paginasLeidas)
        print(f"Páginas leidad {paginas}. Total leído: {self._paginasLeidas}/{self._paginasTotales}")

    def consultarProgreso(self) -> float:
        if self._paginasTotales == 0:
            return 0.0
        
        progreso = (self._paginasLeidas / self._paginasTotales) * 100
        return round(progreso, 2)