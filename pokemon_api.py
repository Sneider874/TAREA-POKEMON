# nombre del archivo: pokemon_api.py

import requests

class PokemonAPI:
    """
    Clase para gestionar la conexión con la PokéAPI y la construcción
    del grafo de evoluciones.
    """
    def __init__(self, id_cadena_evolucion):
        """
        Constructor de la clase.
        Inicializa la URL de la API con el ID de la cadena de evolución.
        """
        self.url = f"https://pokeapi.co/api/v2/evolution-chain/{id_cadena_evolucion}/"
        self.grafo = {}

    def obtener_datos_evolucion(self):
        """
        Realiza la petición a la API para obtener los datos.
        Retorna los datos en formato JSON o None si hay un error.
        """
        print(f"1. Obteniendo datos desde: {self.url}")
        try:
            response = requests.get(self.url)
            response.raise_for_status()  # Lanza excepción si ocurre un error HTTP
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f" Error al obtener datos de la API: {e}")
            return None

    def construir_grafo(self, chain_data):
        """
        Construye un grafo (lista de adyacencia) a partir de los datos de la API.
        """
        print("\n2. Construyendo el grafo a partir de los datos...")
        
        def procesar_evolucion(node):
            """Función auxiliar recursiva para procesar cada nodo."""
            nombre_actual = node['species']['name']
            self.grafo[nombre_actual] = []
            
            for evolucion in node['evolves_to']:
                nombre_siguiente = evolucion['species']['name']
                self.grafo[nombre_actual].append(nombre_siguiente)
                procesar_evolucion(evolucion)

        # Inicia el recorrido desde el primer Pokémon de la cadena
        if chain_data and 'chain' in chain_data:
            procesar_evolucion(chain_data['chain'])
            print(" Grafo creado correctamente.")
            print(self.grafo)
        
        return self.grafo