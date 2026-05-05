from fastapi import FastAPI
from mangum import Mangum
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI()

# Configuración de CORS
origins = [
    "http://localhost",  
    "http://localhost:3000",
    "https://testapimanu.pages.dev"  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Datos
datos = [
    {"id": 1, "nombre": "EL PONCHO", "edad": 25, "pais": "GUACOCHE", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 2, "nombre": "EL PEPO", "edad": 30, "pais": "EL TOTUMO", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 3, "nombre": "EL MENBER", "edad": 22, "pais": "TOCAINA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 4, "nombre": "LA MARIA", "edad": 28, "pais": "MOROCHOA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 5, "nombre": "LUCHO", "edad": 35, "pais": "LA PAZ", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 6, "nombre": "Sofía", "edad": 27, "pais": "LA NEVADA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 7, "nombre": "Pedro", "edad": 40, "pais": "LOS HATICOS", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 8, "nombre": "Lucía", "edad": 19, "pais": "SOLONDRIA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 9, "nombre": "Carlos", "edad": 33, "pais": "VALLEDUPAR", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 10, "nombre": "Ana", "edad": 24, "pais": "BARRANQUILLA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},

    {"id": 11, "nombre": "Manuel", "edad": 29, "pais": "CARTAGENA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 12, "nombre": "Marta", "edad": 31, "pais": "SANTA MARTA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 13, "nombre": "Luis", "edad": 45, "pais": "RIOHACHA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 14, "nombre": "Camila", "edad": 26, "pais": "MAICAO", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 15, "nombre": "Andrés", "edad": 38, "pais": "FONSECA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 16, "nombre": "Paula", "edad": 21, "pais": "SAN JUAN", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 17, "nombre": "Diego", "edad": 34, "pais": "VILLANUEVA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 18, "nombre": "Valentina", "edad": 23, "pais": "URUMITA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 19, "nombre": "Fernando", "edad": 41, "pais": "DIBULLA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 20, "nombre": "Daniela", "edad": 28, "pais": "ALBANIA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 21, "nombre": "Ricardo", "edad": 36, "pais": "HATONUEVO", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 22, "nombre": "Natalia", "edad": 27, "pais": "BOSCONIA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 23, "nombre": "Héctor", "edad": 39, "pais": "AGUACHICA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 24, "nombre": "Laura", "edad": 22, "pais": "CODAZZI", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 25, "nombre": "Oscar", "edad": 44, "pais": "CHIRIGUANA", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"},
    {"id": 26, "nombre": "Sebastian", "edad": 23, "pais": "LA PAZ", "imagen": "https://pixabay.com/es/images/download/gdj-abraham-lincoln-8502774_1920.png"}

]

@app.get("/")
def get_datos():
    return {
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "total": len(datos),
        "datos": datos
    }

# handler para serverless
handler = Mangum(app)