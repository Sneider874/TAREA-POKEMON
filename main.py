# nombre del archivo: main.py

# Importamos las clases desde los otros archivos
from pokemon_api import PokemonAPI
from busqueda import Buscador

def menu_interactivo():
    """
    Función principal que ejecuta el menú y la lógica del programa.
    """
    # ID de la cadena de evolución de Bulbasaur
    ID_CADENA = 1

    # 1. Crear una instancia de PokemonAPI y obtener los datos
    api = PokemonAPI(id_cadena_evolucion=ID_CADENA)
    datos_api = api.obtener_datos_evolucion()

    # Si no se pudieron obtener los datos, terminar el programa
    if not datos_api:
        return

    # 2. Construir el grafo y obtener la lista de Pokémon
    grafo_pokemon = api.construir_grafo(datos_api)
    
    # Extraer y ordenar los nodos del grafo para la búsqueda
    print("\n3. Preparando la lista de Pokémon para la búsqueda...")
    nodos_pokemon = sorted(list(grafo_pokemon.keys()))
    print("Pokémon ordenados alfabéticamente:")
    print(nodos_pokemon)

    # 3. Crear una instancia del Buscador
    buscador = Buscador()
    
    # 4. Iniciar el bucle del menú interactivo
    print("\n BÚSQUEDA INTERACTIVA (Escribe 'salir' para terminar)")
    while True:
        nombre_a_buscar = input("\nIngresa el nombre de un Pokémon: ").lower().strip()
        
        if nombre_a_buscar == 'salir':
            print(" ¡Adiós!")
            break
        
        if not nombre_a_buscar:
            print(" Por favor, ingresa un nombre.")
            continue
            
        # Realizar la búsqueda utilizando la instancia de Buscador
        encontrado = buscador.buscar(nodos_pokemon, nombre_a_buscar)
        
        if encontrado:
            print(f"  Sí, '{nombre_a_buscar.capitalize()}' forma parte de esta cadena de evolución.")
        else:
            print(f"  No, '{nombre_a_buscar.capitalize()}' no pertenece a esta cadena de evolución.")


if __name__ == "__main__":
    # Llama a la función del menú para iniciar el programa
    menu_interactivo()