from pymongo import MongoClient
from datetime import datetime

# CONEXION

cliente = MongoClient("mongodb://localhost:27017/")

db = cliente["biblioteca_db"]

coleccion = db["libros"]

# LIMPIAR COLECCION
coleccion.delete_many({})

# LIBROS

libros = [

    {
        "titulo": "Clean Code",
        "autor": "Robert Martin",
        "anio": 2008,
        "genero": "Programacion",
        "stock": 10,
        "fecha_ingreso": datetime(2026, 5, 1),

        "editorial": {
            "nombre": "Prentice Hall",
            "pais": "USA"
        },

        "prestamos": [
            {
                "usuario": "Kevin",
                "fecha_prestamo": datetime(2026, 5, 2),
                "devuelto": False
            }
        ]
    },

    {
        "titulo": "Python Avanzado",
        "autor": "Guido Rossum",
        "anio": 2020,
        "genero": "Programacion",
        "stock": 5,
        "fecha_ingreso": datetime(2026, 5, 3),

        "editorial": {
            "nombre": "TechBooks",
            "pais": "Chile"
        },

        "prestamos": [
            {
                "usuario": "Maria",
                "fecha_prestamo": datetime(2026, 5, 4),
                "devuelto": True
            }
        ]
    },

    {
        "titulo": "MongoDB Total",
        "autor": "Juan Perez",
        "anio": 2019,
        "genero": "Base de Datos",
        "stock": 7,
        "fecha_ingreso": datetime(2026, 5, 5),

        "editorial": {
            "nombre": "DBBooks",
            "pais": "Argentina"
        },

        "prestamos": [
            {
                "usuario": "Carlos",
                "fecha_prestamo": datetime(2026, 5, 6),
                "devuelto": False
            }
        ]
    },

    {
        "titulo": "Redes Cisco",
        "autor": "Cisco Press",
        "anio": 2018,
        "genero": "Redes",
        "stock": 12,
        "fecha_ingreso": datetime(2026, 5, 2),

        "editorial": {
            "nombre": "Cisco",
            "pais": "USA"
        },

        "prestamos": [
            {
                "usuario": "Ana",
                "fecha_prestamo": datetime(2026, 5, 7),
                "devuelto": True
            }
        ]
    },

    {
        "titulo": "Seguridad Informatica",
        "autor": "Kevin Mitnick",
        "anio": 2015,
        "genero": "Ciberseguridad",
        "stock": 4,
        "fecha_ingreso": datetime(2026, 5, 8),

        "editorial": {
            "nombre": "SecurityBooks",
            "pais": "USA"
        },

        "prestamos": [
            {
                "usuario": "Luis",
                "fecha_prestamo": datetime(2026, 5, 9),
                "devuelto": False
            }
        ]
    },

    {
        "titulo": "HTML y CSS",
        "autor": "Jon Duckett",
        "anio": 2016,
        "genero": "Web",
        "stock": 15,
        "fecha_ingreso": datetime(2026, 5, 4),

        "editorial": {
            "nombre": "WebBooks",
            "pais": "España"
        },

        "prestamos": [
            {
                "usuario": "Pedro",
                "fecha_prestamo": datetime(2026, 5, 10),
                "devuelto": True
            }
        ]
    },

    {
        "titulo": "Java desde Cero",
        "autor": "James Gosling",
        "anio": 2017,
        "genero": "Programacion",
        "stock": 6,
        "fecha_ingreso": datetime(2026, 5, 6),

        "editorial": {
            "nombre": "Oracle Books",
            "pais": "USA"
        },

        "prestamos": [
            {
                "usuario": "Camila",
                "fecha_prestamo": datetime(2026, 5, 11),
                "devuelto": False
            }
        ]
    },

    {
        "titulo": "Inteligencia Artificial",
        "autor": "Andrew Ng",
        "anio": 2021,
        "genero": "IA",
        "stock": 8,
        "fecha_ingreso": datetime(2026, 5, 7),

        "editorial": {
            "nombre": "AIBooks",
            "pais": "Canada"
        },

        "prestamos": [
            {
                "usuario": "Sofia",
                "fecha_prestamo": datetime(2026, 5, 12),
                "devuelto": False
            }
        ]
    }

]

# INSERTAR

coleccion.insert_many(libros)

print("8 libros insertados correctamente")