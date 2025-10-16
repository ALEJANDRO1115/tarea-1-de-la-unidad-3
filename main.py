
from pokemon import Pokemon

pokemons = []

def menu():
    while True:
        print("\n--- MENÚ POKÉMON ---")   
        print("1. Capturar Pokémon")
        print("2. Entrenar Pokémon")
        print("3. Ver información")
        print("4. Atacar")
        print("5. Ver total de Pokémon")
        print("6. Liberar Pokémon")
        print("7. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            tipo = input("Tipo: ")
            ataque = int(input("Ataque: "))
            defensa = int(input("Defensa: "))
            salud = int(input("Salud: "))
            pokemons.append(Pokemon(nombre, tipo, ataque, defensa, salud))

        elif opcion == "2":
            for i, p in enumerate(pokemons):
                print(f"{i}. {p.nombre}")
            idx = int(input("Selecciona Pokémon: "))
            mejoras = input("Mejoras (ataque, defensa, salud): ").split(",")
            if mejoras[0]:
                mejoras = list(map(int, mejoras))
                pokemons[idx].entrenar(*mejoras)
            else:
                pokemons[idx].entrenar()

        elif opcion == "3":
            for p in pokemons:
                p.mostrar_info()

        elif opcion == "4":
            for i, p in enumerate(pokemons):
                print(f"{i}. {p.nombre}")
            atacante = int(input("Atacante: "))
            objetivo = int(input("Objetivo: "))
            pokemons[atacante].atacar(pokemons[objetivo])

        elif opcion == "5":
            Pokemon.total_pokemons()

        elif opcion == "6":
            for i, p in enumerate(pokemons):
                print(f"{i}. {p.nombre}")
            idx = int(input("Selecciona Pokémon a liberar: "))
            liberado = pokemons.pop(idx)
            del liberado

        elif opcion == "7":
            print("¡Hasta la próxima, entrenador!")
            break

        else:
            print(" Opción inválida.")

if __name__ == "__main__":
    menu()
