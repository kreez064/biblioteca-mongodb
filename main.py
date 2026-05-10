from pymongo import MongoClient
from datetime import datetime
from pprint import pprint

# ====================================
# CONEXION A MONGODB
# ====================================

cliente = MongoClient("mongodb://localhost:27017/")

db = cliente["biblioteca_db"]

coleccion = db["libros"]

# ====================================
# CREATE -> CREAR LIBRO
# ====================================

def crear_libro():

    titulo = input("Titulo: ")
    autor = input("Autor: ")
    anio = int(input("Año: "))
    genero = input("Genero: ")
    stock = int(input("Stock: "))

    editorial_nombre = input("Nombre editorial: ")
    editorial_pais = input("Pais editorial: ")

    usuario = input("Usuario prestamo: ")

    libro = {

        # CAMPOS RAIZ
        "titulo": titulo,
        "autor": autor,
        "anio": anio,
        "genero": genero,
        "stock": stock,

        # CAMPO FECHA
        "fecha_ingreso": datetime.now(),

        # SUBDOCUMENTO
        "editorial": {
            "nombre": editorial_nombre,
            "pais": editorial_pais
        },

        # ARRAY DE SUBDOCUMENTOS
        "prestamos": [
            {
                "usuario": usuario,
                "fecha_prestamo": datetime.now(),
                "devuelto": False
            }
        ]
    }

    resultado = coleccion.insert_one(libro)

    print("\nLibro creado correctamente")
    print("ID:", resultado.inserted_id)

# ====================================
# READ -> LISTAR LIBROS
# ====================================

def listar_libros():

    libros = coleccion.find()

    print("\n===== LISTA DE LIBROS =====")

    for libro in libros:
        pprint(libro)

# ====================================
# READ -> BUSCAR CON OPERADOR
# $gt = mayor que
# ====================================

def buscar_stock():

    stock = int(input("Mostrar libros con stock mayor a: "))

    libros = coleccion.find({
        "stock": {
            "$gt": stock
        }
    })

    print("\n===== RESULTADOS =====")

    for libro in libros:
        pprint(libro)

# ====================================
# READ -> BUSCAR CON REGEX
# ====================================

def buscar_titulo():

    texto = input("Texto del titulo: ")

    libros = coleccion.find({
        "titulo": {
            "$regex": texto,
            "$options": "i"
        }
    })

    print("\n===== RESULTADOS =====")

    for libro in libros:
        pprint(libro)

# ====================================
# READ -> BUSCAR POR FECHAS
# ====================================

def buscar_fechas():

    fecha_inicio = input("Fecha inicio (YYYY-MM-DD): ")
    fecha_fin = input("Fecha fin (YYYY-MM-DD): ")

    inicio = datetime.strptime(
        fecha_inicio,
        "%Y-%m-%d"
    )

    fin = datetime.strptime(
        fecha_fin,
        "%Y-%m-%d"
    )

    libros = coleccion.find({

        "fecha_ingreso": {

            "$gte": inicio,
            "$lte": fin
        }
    })

    print("\n===== RESULTADOS =====")

    for libro in libros:
        pprint(libro)

# ====================================
# READ -> BUSCAR EN SUBDOCUMENTO
# ====================================

def buscar_editorial():

    editorial = input("Nombre editorial: ")

    libros = coleccion.find({

        "editorial.nombre": editorial

    })

    print("\n===== RESULTADOS =====")

    for libro in libros:
        pprint(libro)

# ====================================
# UPDATE -> ACTUALIZAR STOCK
# ====================================

def actualizar_stock():

    titulo = input("Titulo del libro: ")

    nuevo_stock = int(input("Nuevo stock: "))

    print("\nANTES DEL UPDATE")

    libro_antes = coleccion.find_one({
        "titulo": titulo
    })

    pprint(libro_antes)

    resultado = coleccion.update_one(

        {"titulo": titulo},

        {
            "$set": {
                "stock": nuevo_stock
            }
        }
    )

    print("\nDESPUES DEL UPDATE")

    libro_despues = coleccion.find_one({
        "titulo": titulo
    })

    pprint(libro_despues)

    print("\nDocumentos modificados:",
          resultado.modified_count)

# ====================================
# UPDATE -> ARRAY DE SUBDOCUMENTOS
# ====================================

def agregar_prestamo():

    titulo = input("Titulo libro: ")

    usuario = input("Nombre usuario: ")

    resultado = coleccion.update_one(

        {"titulo": titulo},

        {
            "$push": {

                "prestamos": {

                    "usuario": usuario,
                    "fecha_prestamo": datetime.now(),
                    "devuelto": False
                }
            }
        }
    )

    print("\nPrestamo agregado")
    print("Documentos modificados:",
          resultado.modified_count)

# ====================================
# DELETE -> ELIMINAR LIBRO
# ====================================

def eliminar_libro():

    titulo = input("Titulo libro eliminar: ")

    libro = coleccion.find_one({
        "titulo": titulo
    })

    if libro:

        print("\nLIBRO ENCONTRADO")

        pprint(libro)

        confirmar = input(
            "\nSeguro que desea eliminar? (s/n): "
        )

        if confirmar.lower() == "s":

            resultado = coleccion.delete_one({
                "titulo": titulo
            })

            print("\nLibro eliminado")

            print("Documentos eliminados:",
                  resultado.deleted_count)

    else:
        print("Libro no encontrado")

# ====================================
# MENU
# ====================================

while True:

    print("\n========== BIBLIOTECA ==========")

    print("1. Crear libro")
    print("2. Listar libros")
    print("3. Buscar stock mayor")
    print("4. Buscar titulo regex")
    print("5. Buscar por fechas")
    print("6. Buscar por editorial")
    print("7. Actualizar stock")
    print("8. Agregar prestamo")
    print("9. Eliminar libro")
    print("0. Salir")

    opcion = input("\nSeleccione opcion: ")

    if opcion == "1":
        crear_libro()

    elif opcion == "2":
        listar_libros()

    elif opcion == "3":
        buscar_stock()

    elif opcion == "4":
        buscar_titulo()

    elif opcion == "5":
        buscar_fechas()

    elif opcion == "6":
        buscar_editorial()

    elif opcion == "7":
        actualizar_stock()

    elif opcion == "8":
        agregar_prestamo()

    elif opcion == "9":
        eliminar_libro()

    elif opcion == "0":
        print("\nSaliendo...")
        break

    else:
        print("\nOpcion invalida")