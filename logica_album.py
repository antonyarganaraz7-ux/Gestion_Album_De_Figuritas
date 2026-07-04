"""
Laboratorio de Aplicaciones II - 6° G
Trabajo Práctico N° 6: Gestión de Álbum de Figuritas 
Esta parte contiene las clases figuritas, sobres y el album de la copa del mundo 2026
"""

import random

# ---------------------------------------------------------------------------
# Base de datos de figuritas (jugador, equipo)
# Sacada del álbum Panini FIFA World Cup 26 (algunos de los 48 seleccionados)
# ---------------------------------------------------------------------------
BASE_DE_DATOS_JUGADORES = [
    ("Luis Malagón", "México"),
    ("Hirving Lozano", "México"),
    ("Raúl Jiménez", "México"),
    ("Alexis Vega", "México"),
    ("Ronwen Williams", "South Africa"),
    ("Lyle Foster", "South Africa"),
    ("Alphonso Davies", "Canada"),
    ("Jonathan David", "Canada"),
    ("Matt Freese", "USA"),
    ("Christian Pulisic", "USA"),
    ("Folarin Balogun", "USA"),
    ("Casemiro", "Brazil"),
    ("Vinícius Júnior", "Brazil"),
    ("Rodrygo", "Brazil"),
    ("Raphinha", "Brazil"),
    ("Estêvão", "Brazil"),
    ("Achraf Hakimi", "Morocco"),
    ("Brahim Díaz", "Morocco"),
    ("Florian Wirtz", "Germany"),
    ("Jamal Musiala", "Germany"),
    ("Kai Havertz", "Germany"),
    ("Joshua Kimmich", "Germany"),
    ("Xavi Simons", "Netherlands"),
    ("Memphis Depay", "Netherlands"),
    ("Cody Gakpo", "Netherlands"),
    ("Virgil van Dijk", "Netherlands"),
    ("Takefusa Kubo", "Japan"),
    ("Kaoru Mitoma", "Japan"),
    ("Rodri", "Spain"),
    ("Pedri", "Spain"),
    ("Lamine Yamal", "Spain"),
    ("Nico Williams", "Spain"),
    ("Darwin Núñez", "Uruguay"),
    ("Federico Valverde", "Uruguay"),
    ("Rodrigo Bentancur", "Uruguay"),
    ("Kylian Mbappé", "France"),
    ("Ousmane Dembélé", "France"),
    ("Bradley Barcola", "France"),
    ("Sadio Mané", "Senegal"),
    ("Nicolas Jackson", "Senegal"),
    ("Lionel Messi", "Argentina"),
    ("Julián Álvarez", "Argentina"),
    ("Lautaro Martínez", "Argentina"),
    ("Enzo Fernández", "Argentina"),
    ("Riyad Mahrez", "Algeria"),
    ("Cristiano Ronaldo", "Portugal"),
    ("Bruno Fernandes", "Portugal"),
    ("Rafael Leão", "Portugal"),
    ("Luis Díaz", "Colombia"),
    ("James Rodríguez", "Colombia"),
    ("Luis Suárez", "Colombia"),
    ("Harry Kane", "England"),
    ("Jude Bellingham", "England"),
    ("Bukayo Saka", "England"),
    ("Cole Palmer", "England"),
    ("Luka Modrić", "Croatia"),
    ("Mohammed Salah", "Egypt"),
    ("Erling Haaland", "Norway"),
    ("Martin Ødegaard", "Norway"),
    ("Kevin De Bruyne", "Belgium"),
    ("Romelu Lukaku", "Belgium"),
    ("Granit Xhaka", "Switzerland"),
    ("Alexander Isak", "Sweden"),
    ("Viktor Gyökeres", "Sweden"),
]


class Figurita:
    """Representa una figurita individual del álbum."""

    def __init__(self, id, nombre_jugador, equipo):
        self.id = id
        self.nombre_jugador = nombre_jugador
        self.equipo = equipo

    def __str__(self):
        return f"[{self.id}] {self.nombre_jugador} ({self.equipo})"

    def __repr__(self):
        return self.__str__()


class Sobre:
    """Representa un sobre de figuritas: al abrirse genera 5 figuritas al azar."""

    def __init__(self):
        self.contenido = []
        self.generar_figuritas()

    def generar_figuritas(self):
        """Genera 5 figuritas aleatorias tomadas de la base de datos de jugadores."""
        for _ in range(5):
            jugador, equipo = random.choice(BASE_DE_DATOS_JUGADORES)
            # El id identifica a la figurita dentro del álbum (1 a N)
            id_figurita = BASE_DE_DATOS_JUGADORES.index((jugador, equipo)) + 1
            nueva_fig = Figurita(id_figurita, jugador, equipo)
            self.contenido.append(nueva_fig)


class Album:
    """Representa el álbum del usuario, con las figuritas ya pegadas."""

    TOTAL_FIGURITAS = len(BASE_DE_DATOS_JUGADORES)

    def __init__(self, propietario):
        self.propietario = propietario
        self.figuritas_pegadas = []

    def pegar_figurita(self, fig):
        """Pega una figurita en el álbum si todavía no está repetida.

        Retorna True si se pegó correctamente, False si ya estaba (repetida).
        """
        if any(f.id == fig.id for f in self.figuritas_pegadas):
            return False
        self.figuritas_pegadas.append(fig)
        return True

    def contar_faltantes(self):
        """Devuelve la cantidad de figuritas que faltan para completar el álbum."""
        return self.TOTAL_FIGURITAS - len(self.figuritas_pegadas)

    def porcentaje_completado(self):
        """Devuelve el porcentaje de avance del álbum (0 a 100)."""
        return round((len(self.figuritas_pegadas) / self.TOTAL_FIGURITAS) * 100, 2)

    def mostrar_estado(self):
        """Imprime el estado actual del álbum."""
        print(f"\n--- Álbum de {self.propietario} ---")
        if not self.figuritas_pegadas:
            print("Todavía no pegaste ninguna figurita.")
        else:
            for f in sorted(self.figuritas_pegadas, key=lambda x: x.id):
                print(f"  {f}")
        print(f"Total pegadas: {len(self.figuritas_pegadas)}/{self.TOTAL_FIGURITAS} "
              f"({self.porcentaje_completado()}%)")
