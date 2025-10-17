# nombre del archivo: busqueda.py

class Buscador:
    """
    Clase que contiene algoritmos de búsqueda.
    """
    def busqueda_binaria_recursiva(self, lista_ordenada, objetivo, izquierda, derecha):
        """
        Implementación recursiva del algoritmo de búsqueda binaria.
        """
        # Caso base: si los punteros se cruzan, el elemento no está en la lista.
        if izquierda > derecha:
            return False

        # Calcular el punto medio
        medio = (izquierda + derecha) // 2
        valor_medio = lista_ordenada[medio]

        print(f"Punteros: Izquierda={izquierda}, Derecha={derecha}, Medio={medio} ('{valor_medio}')")

        # Caso base: si el valor medio es el objetivo, lo encontramos.
        if valor_medio == objetivo:
            return True
        
        # Llamada recursiva: si el objetivo es mayor, buscar en la mitad derecha.
        elif valor_medio < objetivo:
            return self.busqueda_binaria_recursiva(lista_ordenada, objetivo, medio + 1, derecha)
        
        # Llamada recursiva: si el objetivo es menor, buscar en la mitad izquierda.
        else:
            return self.busqueda_binaria_recursiva(lista_ordenada, objetivo, izquierda, medio - 1)

    def buscar(self, lista_ordenada, objetivo):
        """
        Método principal que inicia la búsqueda binaria recursiva.
        """
        print(f"\n Buscando '{objetivo}' en la lista: {lista_ordenada}")
        resultado = self.busqueda_binaria_recursiva(lista_ordenada, objetivo, 0, len(lista_ordenada) - 1)
        
        if not resultado:
            print(f" '{objetivo}' no fue encontrado en la lista.")
        else:
            print(f" Encontrado '{objetivo}' está en la lista.")
    
        return resultado