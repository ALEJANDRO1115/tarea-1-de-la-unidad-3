
class Pokemon:
    total_creados = 0

    def __init__(self, nombre, tipo, ataque, defensa, salud):
        self.nombre = nombre
        self.tipo = tipo
        self.nivel = 1
        self.ataque = ataque
        self.defensa = defensa
        self.salud = salud
        Pokemon.total_creados += 1
        print(f" ¡{self.nombre} ha sido capturado!")

    def entrenar(self, *args):
        self.nivel += 1
        if args:
            if len(args) >= 1: self.ataque += args[0]
            if len(args) >= 2: self.defensa += args[1]
            if len(args) >= 3: self.salud += args[2]
        else:
            self.ataque += 2
            self.defensa += 2
            self.salud += 5

    def mostrar_info(self):
        print(f"{self.nombre} | Tipo: {self.tipo} | Nivel: {self.nivel} | Ataque: {self.ataque} | Defensa: {self.defensa} | Salud: {self.salud}")

    def atacar(self, objetivo):
        daño = max(0, self.ataque - objetivo.defensa)
        objetivo.salud -= daño
        print(f"{self.nombre} atacó a {objetivo.nombre} causando {daño} de daño.")

    @classmethod
    def total_pokemons(cls):
        print(f"Total de Pokémon creados: {cls.total_creados}")

    def __del__(self):
        print(f" {self.nombre} ha sido liberado ")
