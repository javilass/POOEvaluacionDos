import datetime

class Parcela:
    def __init__(self, idParcela: int, superficieHa: float, cultivoActual: str):
        if not isinstance(idParcela, int):
            raise TypeError("El ID de parcela debe ser un número entero")
        if not (isinstance(superficieHa, (int, float)) and superficieHa > 0):
            raise ValueError("La superficie debe ser un número mayor a 0")
        if not (isinstance(cultivoActual, str) and cultivoActual):
            raise ValueError("El cultivo actual no puede estar en blanco")

        self._idParcela = idParcela
        self._superficieHa = round(superficieHa, 2)
        self._cultivoActual = cultivoActual
        self._estado = "activa"
        self._historialEventos = []
        self._registrarEvento("Creación", f"Parcela de superficie {self._superficieHa}Ha y cultivo '{self._cultivoActual}'")

    # Getters
    @property
    def idParcela(self) -> int:
        return self._idParcela
    @property
    def superficieHa(self) -> float:
        return self._superficieHa
    @property
    def cultivoActual(self) -> str:
        return self._cultivoActual
    @property
    def estado(self) -> str:
        return self._estado
    @property
    def historialEventos(self) -> list:
        return self._historialEventos.copy()

    # Métodos privados
    def _registrarEvento(self, tipo: str, detalle: str):
        evento = {
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "tipo": tipo,
            "detalle": detalle
        }
        self._historialEventos.append(evento)

    # Operaciones
    def actualizarCultivo(self, nuevoCultivo: str):
        if self._estado == "inactiva":
            print(f"Parcela {self._idParcela} inactiva")
            return
        if not (isinstance(nuevoCultivo, str) and nuevoCultivo):
            print("El nuevo cultivo no puede estar en blanco")
            return
        
        cultivoAnterior = self._cultivoActual
        self._cultivoActual = nuevoCultivo
        self._registrarEvento("Cambio de cultivo", f"Cultivo cambiado de '{cultivoAnterior}' a '{self._cultivoActual}'")
        print(f"Cultivo cambiado a '{self._cultivoActual}'")

    def activar(self, motivo: str):
        if self._estado == "activa":
            print(f"Parcela {self._idParcela} ya se encuentra activa")
            return
        self._estado = "activa"
        self._registrarEvento("Activación", f"Motivo: {motivo}")
        print(f"Parcela {self._idParcela} activada")
    
    def desactivar(self, motivo: str):
        if self._estado == "inactiva":
            print(f"Parcela {self._idParcela} se encuentra inactiva")
            return
        self._estado = "inactiva"
        self._registrarEvento("Desactivación", f"Motivo: {motivo}")
        print(f"Parcela {self._idParcela} desactivada")

    def rectificarSuperficie(self, nuevaSuperficie: float, motivo: str):
        if not (isinstance(nuevaSuperficie, (int, float)) and nuevaSuperficie > 0):
            print("La nueva superficie debe ser mayor a 0")
            return
            
        valorPrevio = self._superficieHa
        self._superficieHa = round(nuevaSuperficie, 2)
        detalle = f"Valor previo: {valorPrevio} ha, Valor nuevo: {self._superficieHa} ha. Motivo: {motivo}"
        self._registrarEvento("Rectificación de Superficie", detalle)
        print(f"Superficie de la parcela {self._idParcela} rectificada a {self._superficieHa} ha.")




class ParcelaConRiego(Parcela):
    def __init__(self, idParcela: int, superficieHa: float, cultivoActual: str, tasaRiegoLHa: float = 1500.0, umbralMinLitros: float = 2000.0):
        super().__init__(idParcela, superficieHa, cultivoActual)
        
        self._litrosDisponibles = 0.0
        self._tasaRiegoLHa = tasaRiegoLHa
        self._umbralMinLitros = umbralMinLitros
        self._estadoRiego = "habilitado" if self.estado == "activa" else "inhabilitado"
        self._eventosRiego = []

    # Getters
    @property
    def litrosDisponibles(self) -> float:
        return self._litrosDisponibles
    @property
    def eventosRiego(self) -> list:
        return self._eventosRiego.copy()

    # Métodos privados
    def _registrarEventoRiego(self, modo: str, litrosSolicitados: float, litrosAplicados: float, saldoAntes: float, saldoDespues: float):
        evento = {
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "modo": modo,
            "litrosSolicitados": litrosSolicitados,
            "litrosAplicados": litrosAplicados,
            "saldoAntes": saldoAntes,
            "saldoDespues": saldoDespues
        }
        self._eventosRiego.append(evento)

    # Operaciones
    def configurarTasa(self, lHa: float):
        if not (isinstance(lHa, (int, float)) and lHa > 0):
            print("La tasa de riego debe ser mayor a 0")
            return
        self._tasaRiegoLHa = lHa
        print(f"Tasa de riego actualizada a {self._tasaRiegoLHa} L/Ha")

    def configurarUmbral(self, litros: float):
        if not (isinstance(litros, (int, float)) and litros >= 0):
            print("El umbral mínimo de litros debe ser mayor o igual que 0")
            return
        self._umbralMinLitros = litros
        print(f"Umbral mínimo de litros actualizado a {self._umbralMinLitros} L")
    
    def habilitarRiego(self):
        self._estadoRiego = "habilitado"
        print("Sistema de riego habilitado")

    def inhabilitarRiego(self):
        self._estadoRiego = "inhabilitado"
        print("Sistema de riego inhabilitado")
    
    # Sobrescritura de método
    def desactivar(self, motivo: str):
        super().desactivar(motivo)
        self.inhabilitarRiego()

    # Operaciones de Riego
    def cargarAgua(self, litros: float):
        if not (isinstance(litros, (int, float)) and litros > 0):
            print("La cantidad de litros a cargar debe ser mayor que 0")
            return
        
        saldoAntes = self._litrosDisponibles
        self._litrosDisponibles += litros
        self._registrarEventoRiego("carga", litros, litros, saldoAntes, self._litrosDisponibles)
        print(f"Se cargaron {litros} L. Saldo actual: {self._litrosDisponibles} L")

    def regarAutomatico(self, modo: str):
        if self.estado == "inactiva":
            print("Riego rechazado: La parcela está inactiva")
            return
        if self._estadoRiego == "inhabilitado":
            print("Riego rechazado: El sistema de riego está inhabilitado")
            return
        if self._tasaRiegoLHa <= 0:
            print("Riego rechazado: La tasa de riego no es válida")
            return
        if modo not in ["estricto", "parcial"]:
            print(f"Riego rechazado: Modo '{modo}' no reconocido")
            return
            
        demanda = self.superficieHa * self._tasaRiegoLHa
        saldoAntes = self._litrosDisponibles
        litrosAAplicar = 0.0

        print(f"Riego (Modo: {modo})")
        print(f"Demanda calculada: {demanda:.2f} L")
        print(f"Litros disponibles: {saldoAntes:.2f} L")
        print(f"Umbral mínimo: {self._umbralMinLitros:.2f} L")

        if modo == "estricto":
            if saldoAntes - demanda >= self._umbralMinLitros:
                litrosAAplicar = demanda
            else:
                print("Riego rechazado (Estricto)")
                self._registrarEventoRiego("rechazado-estricto", demanda, 0, saldoAntes, saldoAntes)
                return
        elif modo == "parcial":
            disponibleSobreUmbral = saldoAntes - self._umbralMinLitros
            if disponibleSobreUmbral > 0:
                litrosAAplicar = min(demanda, disponibleSobreUmbral)
            else:
                litrosAAplicar = 0

        self._litrosDisponibles -= litrosAAplicar
        self._registrarEventoRiego(modo, demanda, litrosAAplicar, saldoAntes, self._litrosDisponibles)
        print(f"Riego realizado: Se utilizaron {litrosAAplicar:.2f} L. Litros disponibles tras la operación: {self._litrosDisponibles:.2f} L.")