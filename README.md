TP N° 6: Gestión de Álbum de Figuritas (POO)
Laboratorio de Aplicaciones II - 6° G

Este programa simula la gestión de un álbum de figuritas del Mundial 2026,
utilizando Programación Orientada a Objetos. Permite abrir sobres, pegar
figuritas en el álbum (evitando duplicados) y consultar el progreso de
la colección.

Estructura del proyecto

album_tp06/
├── logica_album.py   # Clases del dominio (Figurita, Sobre, Album)
├── main.py            # Menú interactivo por consola
└── README.md

Clases

Figurita

Representa una figurita individual.


Atributos: id, nombre_jugador, equipo.


Sobre

Representa un sobre que, al crearse, genera figuritas al azar.


Atributos: contenido (lista de Figurita).
Métodos: generar_figuritas() → genera 5 figuritas aleatorias
tomadas de una base de datos con jugadores y selecciones reales del
Mundial 2026 (Messi/Argentina, Mbappé/Francia, Yamal/España, etc.).


Album

Representa el álbum del usuario.


Atributos: propietario, figuritas_pegadas (lista de Figurita).
Métodos:

pegar_figurita(fig): pega la figurita si no está repetida
(devuelve True/False).
contar_faltantes(): cantidad de figuritas que faltan para
completar el álbum.
porcentaje_completado(): porcentaje de avance (0 a 100).
mostrar_estado(): imprime el listado de figuritas pegadas y el
resumen de avance.





Menú (main.py)


Abrir sobre: genera un Sobre nuevo con 5 figuritas al azar y
las muestra por pantalla.
Pegar figuritas del sobre: intenta pegar cada figurita del
sobre abierto en el álbum. Avisa si alguna ya estaba repetida.
Ver estado del álbum: lista las figuritas pegadas y el
porcentaje de avance.
Ver cuántas faltan: informa cuántas figuritas faltan para
llegar al 100%.
Salir: termina el programa.


Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del proyecto:

bashpython3 main.py

Al iniciar, pide el nombre del propietario del álbum y luego muestra
el menú interactivo.

Como los sobres se generan al azar sobre esa misma base de datos, es
normal (y buscado) que aparezcan figuritas repetidas entre distintos
sobres, tal como pasa con el álbum real.# Gestion_Album_De_Figuritas
