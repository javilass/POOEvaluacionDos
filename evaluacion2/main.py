# # EJERCICIO 01 - PARCELAS
# from ejercicio01.ejercicio01 import ParcelaConRiego

# # CREAR PARCELA:
# p_riego = ParcelaConRiego(idParcela=1, superficieHa=10.50, cultivoActual="Avena")
# print(f"Parcela creada con ID {p_riego.idParcela}, estado '{p_riego.estado}', cultivo '{p_riego.cultivoActual}'")

# # ACTUALIZAR CULTIVO A CHOCLO:
# p_riego.actualizarCultivo("Choclo")
# print("Último evento en el historial:", p_riego.historialEventos[-1])

# # CONFIGURAR RIEGO:
# p_riego.configurarTasa(1500)
# p_riego.configurarUmbral(2000)

# # RIEGO ESTRICTO:
# # Se resetea la parcela y se carga agua para coincidir con el resultado esperado en el enunciado.
# p_riego_estricto = ParcelaConRiego(idParcela=1, superficieHa=10.5, cultivoActual="Maíz", tasaRiegoLHa=1500, umbralMinLitros=2000)
# p_riego_estricto.cargarAgua(18000) 
# p_riego_estricto.regarAutomatico(modo="estricto") # Saldo final esperado: 18000 - 15750 = 2250 L
# print("Último riego:", p_riego_estricto.eventosRiego[-1])

# # DESACTVAR RIEGO:
# p_riego_estricto.desactivar("Fin de temporada")
# p_riego_estricto.regarAutomatico(modo="estricto") # Debería ser rechazado

# # RIEGO PARCIAL:
# p_riego_parcial = ParcelaConRiego(idParcela=2, superficieHa=10.5, cultivoActual="Soja", tasaRiegoLHa=1500, umbralMinLitros=2000)
# p_riego_parcial.cargarAgua(3000)
# # Demanda=15750, Saldo=3000, Umbral=2000. Disponible sobre umbral = 1000 L. Se aplicarán 1000 L.
# p_riego_parcial.regarAutomatico(modo="parcial")
# print("Último riego:", p_riego_parcial.eventosRiego[-1])

# # INTENTAMOS MODIFICAR LOS LITROS DISPONIBLES:
# try:
#     p_riego_parcial.litrosDisponibles = 99999
# except AttributeError as e:
#     print(f"Se produjo un error de escritura: {e}")

# # HISTORIAL DE EVENTOS:
# for evento in p_riego_estricto.historialEventos:
#     print(evento)
# for evento in p_riego_estricto.eventosRiego:
#     print(evento)



# # EJERCICIO 02 - LIBROS

# from ejercicio02.ejercicio02 import Publicacion, Libro

# #CREAMOS PUBLICACIÓN:
# luna_nueva = Publicacion(idPublicacion=101, titulo="Luna nueva", anio=2009)
# print(f"Publicación creada: '{luna_nueva.titulo}' del año {luna_nueva.anio}")

# # PUBLICACIÓN CON AÑO INVÁLIDO:
# try:
#     anio_invalido = Publicacion(idPublicacion=111, titulo="Título de año inválido", anio=1449)
# except ValueError as e:
#     print(f"Error: el año de lapublicación es inválido -> {e}")

# # CREAMOS LIBRO:
# crepusculo = Libro(idPublicacion=222, titulo="Crepusculo", anio=2008, paginasTotales=570)
# print(f"Libro creado '{crepusculo.titulo}' con {crepusculo.paginasTotales} páginas.")

# # LECTURA:
# crepusculo.leer(255)
# progreso = crepusculo.consultarProgreso()
# print(f"Páginas leídas: {crepusculo.paginasLeidas}, Progreso: {progreso}%")

# # CONSULTAR AVANCE:
# crepusculo.leer(5) # Total leído: 125
# progreso_decimal = crepusculo.consultarProgreso() # (125 / 500) * 100 = 25.0
# print(f"Progreso: {progreso_decimal}%")

# # ACTUALIZAR AÑO:
# crepusculo.actualizarAnio(2008) 
# crepusculo.actualizarAnio(2018) 
# for evento in crepusculo.historialEventos:
#     if evento["campoModificado"] == "anio":
#         print(f"-> {evento}")

# # INTENTAR SKIPPEAR EL ENCAPSULAMIENTO:
# try:
#     crepusculo.paginasLeidas = 300
# except AttributeError as e:
#     print(f"Error al modificar 'paginasLeidas' -> {e}")

# try:
#     crepusculo.paginasTotales = 600
# except AttributeError as e:
#     print(f"Error al modificar 'paginasTotales' -> {e}")



# # EJERCICIO 03 - ACTIVIDAD
# from ejercicio03.ejercicio03 import Actividad, Carrera

# # CREAR ACTIVIDAD
# yoga = Actividad(idActividad=1, nombre="Yoga", duracionMin=60)
# print(f"Actividad creada: '{yoga.nombre}' Duración: {yoga.duracionMin} min")

# # VALIDAMOS RESTICCIÓN EN LA DURACIÓN:
# try:
#     duracion_invalida = Actividad(idActividad=2, nombre="Pausa", duracionMin=0)
# except ValueError as e:
#     print(f"Error: {e}")

# # CREAMOS UNA CARRERA:
# carrera = Carrera(idActividad=3, nombre="Trote con perrito", duracionMin=45)
# carrera.registrarDistancia(10)
# print(f"Carrera '{carrera.nombre}' creada exitosamente!")

# # CALCULAMOS EL RITMO DE LA ACTIVIDAD:
# ritmo = carrera.calcularRitmo()
# if ritmo is not None:
#     print(f"Ritmo: {ritmo} min/km")

# # VALIDAMOS REQUISITO DE KM POSITIVO:
# carrera.registrarDistancia(-5)

# # ACTUALIZAMOS TIMEPO DE ACTIVIDAD:
# carrera.actualizarDuracion(60)
# print(f"Historial: {carrera.historialEventos[-1]}")
# nuevo_ritmo = carrera.calcularRitmo()
# print(f"Ritmo actual: {nuevo_ritmo} min/km")

# # PROBAMOS LA RESTRICCIÓN DEL GETTER:
# try:
#     carrera.distanciaKm = 12
# except AttributeError as e:
#     print(f"Error: {e}")




# #EJERCICIO 04 - VEHICULOS
# from ejercicio04.ejercicio04 import Vehiculo, Auto

# # PROBAMOS LA CLASE VEHICULO
# moto = Vehiculo(idVehiculo=111, patente="MDYY13", pesoKg=350.0)
# moto.consultarFicha()
# moto.actualizarPeso(360.0, "operador_01")
# moto.inhabilitar("Mantenimiento", "admin_01")
# moto.actualizarPeso(3600.0, "operador_01")
# moto.habilitar("Mantenimiento finalizado", "admin_01")
# moto.consultarFicha()

# # PROBAMOS CLASE AUTO (MODIFICAMOS PASAJEROS Y ASIENTOS):
# corsario = Auto(idVehiculo=201, patente="JCLO44", pesoKg=1500, asientosTotales=5)
# corsario.consultarFicha()
# corsario.subirPersonas(4, "usuarioUno")
# corsario.subirPersonas(2, "usuarioDos")

# corsario.bajarPersonas(2, "usuarioUno")
# corsario.reconfigurarAsientos(3, "Equipaje", "taller Pepita")
# corsario.vaciarAuto("Viaje finalizado", "usuarioUno")
# corsario.consultarOcupacion()

# #PROBAMOS EL ENCAPSULAMIENTO (GETTERS):
# try:
#     corsario.patente = "X0X0"
# except AttributeError as e:
#     print(f"Error en {e}")
# try:
#     corsario.ocupantesActuales = 5
# except AttributeError as e:
#     print(f"Error en {e}")



# ## EJERCICIO 05 - PLANETAS:
from ejercicio05.ejercicio05 import CuerpoCeleste, Planeta

# CREAR CUERPO CELESTE:
supernova = CuerpoCeleste(idCeleste=1, nombre="Supernova", masaKg=2e30)
print(f"Creada '{supernova.nombre}' con masa {supernova.masaKg:.1e} kg")

# CREAMOS PLANETA 01:
tierra = Planeta(idCeleste=101, nombre="Tierra", masaKg=5.97e24, radioKm=6371, distanciaSolKm=149600000)
print(f"Creado planeta '{tierra.nombre}'")

# CREAMOS PLANETA 02:
marte = Planeta(idCeleste=102, nombre="Marte", masaKg=6.42e23, radioKm=3389, distanciaSolKm=227900000)
print(f"Creado planeta '{marte.nombre}'")

# CALCULAMOS DENSIDAD DE PLANETA 01:
densidadTierra = tierra.calcularDensidad()
print(f"Densidad calculada: {densidadTierra:,.2f} kg/km³")

# COMPARAR DISTANCIAS:
tierra.compararDistancia(marte)
marte.compararDistancia(tierra)

# PROBAMOS VALIDACIONES DE DATOS:
try:
    Planeta(201, "Planeta inválido", 1e22, 0, 1e8)
except ValueError as e:
    print(f"Error en {e}")
try:
    Planeta(202, "Planeta inválido  2", 1e22, 1000, -5000)
except ValueError as e:
    print(f"Error en {e}\n")

# ACTUALIZAMOS LA MASA DEL PLANETA 02:
marte.actualizarMasa(6.50e23)
print("Historial de Marte:", marte.historialEventos[-1])

# PROBAMOS RESTRICCIONES (GETTERS):
try:
    tierra.radioKm = 7000
except AttributeError as e:
    print(f"Error en {e}")
