import datetime
import re

# Validaciones fuera de las clases: 
patente_regex = r'^[A-Z]{4}[0-9]{2}$'

def _validar_patente(patente: str) -> bool:
    return isinstance(patente, str) and bool(re.match(patente_regex, patente))
def _validar_peso(peso: float) -> bool:
    return isinstance(peso, (int, float)) and peso > 0
def _validar_asientos(asientos: int) -> bool:
    return isinstance(asientos, int) and asientos >= 1


class Vehiculo:
    def __init__(self, idVehiculo: int, patente: str, pesoKg: float):
        if not _validar_patente(patente):
            raise ValueError(f"La patente '{patente}' no es válida")
        if not _validar_peso(pesoKg):
            raise ValueError("El peso debe ser mayor a 0")
        
        self._idVehiculo = idVehiculo
        self._patente = patente
        self._pesoKg = pesoKg
        self._estado = "habilitado"
        self._historialEventos = []
        self._fechaUltimoPesaje = datetime.datetime.now()
        self._conteoCambiosEstado = 0
        self._registrarEvento("sistema", "Creación", f"Vehículo {patente} creado pesando {pesoKg} kg")

    # GETTERS:
    @property
    def idVehiculo(self) -> int: return self._idVehiculo
    @property
    def patente(self) -> str: return self._patente
    @property
    def pesoKg(self) -> float: return self._pesoKg
    @property
    def estado(self) -> str: return self._estado
    @property
    def historialEventos(self) -> list: return self._historialEventos.copy()
    @property
    def fechaUltimoPesaje(self) -> datetime.datetime: return self._fechaUltimoPesaje
    @property
    def conteoCambiosEstado(self) -> int: return self._conteoCambiosEstado

    # OTROS MÉTODOS:
    def _checkHabilitado(self) -> bool:
        if self.estado == "inhabilitado":
            print(f"Vehículo {self.patente} inhabilitado")
            return False
        return True
    
    def _registrarEvento(self, usuario: str, tipoEvento: str, detalle: str):
        self._historialEventos.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "usuario": usuario, "tipoEvento": tipoEvento, "detalle": detalle
        })

    def actualizarPeso(self, nuevoPesoKg: float, usuario: str):
        if not self._checkHabilitado(): return
        if not _validar_peso(nuevoPesoKg):
            print("El nuevo peso no es válido")
            return
        
        valorAnterior = self._pesoKg
        self._pesoKg = nuevoPesoKg
        self._fechaUltimoPesaje = datetime.datetime.now()
        self._registrarEvento(usuario, "Actualización de Peso", f"De {valorAnterior} kg a {nuevoPesoKg} kg.")
        print(f"Vehículo {self.patente} actualizado a {self._pesoKg} kg")

    def habilitar(self, motivo: str, usuario: str):
        if self.estado == "habilitado": return
        self._estado = "habilitado"
        self._conteoCambiosEstado += 1
        self._registrarEvento(usuario, "Cambio de Estado", f"Habilitado por {motivo}")
        print(f"Vehículo {self.patente} habilitado")

    def inhabilitar(self, motivo: str, usuario: str):
        if not self._checkHabilitado(): return
        self._estado = "inhabilitado"
        self._conteoCambiosEstado += 1
        self._registrarEvento(usuario, "Cambio de Estado", f"Inhabilitado POR {motivo}")
        print(f"Vehículo {self.patente} inhabilirado")

    def consultarFicha(self):
        print(f"  Patente: {self.patente} | ID: {self.idVehiculo} | Estado: {self.estado.upper()} | Peso: {self.pesoKg} kg | Último Pesaje: {self.fechaUltimoPesaje.strftime('%Y-%m-%d')} | Cambios de Estado: {self.conteoCambiosEstado}")



class Auto(Vehiculo):
    def __init__(self, idVehiculo: int, patente: str, pesoKg: float, asientosTotales: int, sistemaRetencionInfantil: str = "no"):
        super().__init__(idVehiculo, patente, pesoKg)
        if not _validar_asientos(asientosTotales):
            raise ValueError("El número de asientos debe ser igual o mayor a 1")
            
        self._asientosTotales = asientosTotales
        self._ocupantesActuales = 0
        self._sistemaRetencionInfantil = sistemaRetencionInfantil
        self._eventosOcupacion = []

    @property
    def asientosTotales(self) -> int: return self._asientosTotales
    @property
    def ocupantesActuales(self) -> int: return self._ocupantesActuales

    def _registrarEventoOcupacion(self, usuario: str, accion: str, cantidad: int, antes: int, despues: int):
        self._eventosOcupacion.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "usuario": usuario, "accion": accion, "cantidad": cantidad,
            "ocupantesAntes": antes, "ocupantesDespues": despues
        })

    def subirPersonas(self, n: int, usuario: str):
        if not self._checkHabilitado(): return
        if not (isinstance(n, int) and n > 0):
            print("El número de personas no puede ser negativo")
            return
        if self.ocupantesActuales + n > self.asientosTotales:
            print(f"Excede la capacidad de asientos")
            return
            
        antes = self._ocupantesActuales
        self._ocupantesActuales += n
        self._registrarEventoOcupacion(usuario, "subir", n, antes, self._ocupantesActuales)
        print(f"Subieron {n} personas. Ocupantes: {self.ocupantesActuales}/{self.asientosTotales}")

    def bajarPersonas(self, n: int, usuario: str):
        if not self._checkHabilitado(): return
        if not (isinstance(n, int) and n > 0):
            print("El número de personas no puede ser negativo")
            return

        if self.ocupantesActuales - n < 0:
            print(f"¡Solo hay {self.ocupantesActuales}!")
            return

        antes = self._ocupantesActuales
        self._ocupantesActuales -= n
        self._registrarEventoOcupacion(usuario, "bajar", n, antes, self._ocupantesActuales)
        print(f"Bajaron {n} personas. Ocupantes: {self.ocupantesActuales}/{self.asientosTotales}")
    
    def reconfigurarAsientos(self, nuevoTotal: int, motivo: str, usuario: str):
        if not self._checkHabilitado(): return
        if not _validar_asientos(nuevoTotal):
            print("El total de asientos no es válido")
            return
        if self.ocupantesActuales > nuevoTotal:
            print(f"No se puede reducir a {nuevoTotal} asientos, ya existen {self.ocupantesActuales} personas a bordo")
            return
        
        valorAnterior = self._asientosTotales
        self._asientosTotales = nuevoTotal
        self._registrarEvento(usuario, "Reconfiguración Asientos", f"De {valorAnterior} a {nuevoTotal}. Motivo: {motivo}")

    def vaciarAuto(self, motivo: str, usuario: str):
        if not self._checkHabilitado(): return
        if self.ocupantesActuales == 0: return
        
        antes = self._ocupantesActuales
        self._ocupantesActuales = 0
        self._registrarEventoOcupacion(usuario, "vaciar", antes, antes, self._ocupantesActuales)
        print(f"Auto vaciado por {motivo}")

    def consultarOcupacion(self):
        libres = self.asientosTotales - self.ocupantesActuales
        tasa = (self.ocupantesActuales / self.asientosTotales * 100) if self.asientosTotales > 0 else 0
        print(f" Reporte para: {self.patente} Ocupantes: {self.ocupantesActuales}/{self.asientosTotales} | Libres: {libres} | Tasa: {tasa:.1f}%")
