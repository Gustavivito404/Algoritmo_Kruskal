# Simulador de Árbol de Mínimo y Máximo coste con el algoritmo de Kruskal

import networkx as nx
import matplotlib.pyplot as plt

def construir_grafica_ejemplo():
    """
    Construye la gráfica ponderada de ejemplo.
    Puedes modificar estas aristas si necesitas otro grafo.
    """
    G = nx.Graph()
    G.add_weighted_edges_from([
        (1, 7, 85), (7, 16, 61), (12, 16, 68), (10, 11, 34),
        (14, 10, 65), (6, 5, 99), (15, 13, 64), (1, 11, 60),
        (16, 12, 85), (11, 12, 93), (1, 2, 79), (1, 15, 92),
        (17, 13, 89), (15, 6, 40), (15, 2, 99), (1, 3, 75),
        (15, 14, 69), (6, 17, 79), (2, 5, 59), (1, 12, 82),
        (7, 10, 89), (5, 3, 73), (15, 12, 80)
    ])
    return G


class UnionFind:
    """
    Estructura de datos Union-Find (Conjuntos Disjuntos)
    para manejar componentes y detectar ciclos.
    """

    def __init__(self, elementos):
        self.parent = {x: x for x in elementos}
        self.rank = {x: 0 for x in elementos}

    def find(self, x):
        # Búsqueda con compresión de caminos
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        # Unión por rango
        raiz_a = self.find(a)
        raiz_b = self.find(b)

        if raiz_a == raiz_b:
            return False  # ya estaban en la misma componente

        if self.rank[raiz_a] < self.rank[raiz_b]:
            self.parent[raiz_a] = raiz_b
        elif self.rank[raiz_a] > self.rank[raiz_b]:
            self.parent[raiz_b] = raiz_a
        else:
            self.parent[raiz_b] = raiz_a
            self.rank[raiz_a] += 1

        return True


def kruskal(G, minimo=True):
    """
    Implementación del algoritmo de Kruskal.

    Si minimo = True:
        Construye el árbol de mínimo coste (aristas ordenadas de menor a mayor).
    Si minimo = False:
        Construye el árbol de máximo coste (aristas ordenadas de mayor a menor).

    Regresa:
        lista de aristas (u, v, peso) que forman el árbol.
    También imprime el proceso paso a paso en consola.
    """
    tipo = "mínimo" if minimo else "máximo"
    print("===================================================")
    print(f"Algoritmo de Kruskal para árbol de {tipo} coste")
    print("===================================================\n")

    # Ordenar aristas por peso
    # Para mínimo coste: de menor a mayor (reverse = False)
    # Para máximo coste: de mayor a menor (reverse = True)
    aristas = sorted(
        G.edges(data=True),
        key=lambda e: e[2]['weight'],
        reverse=not minimo
    )

    print("Aristas ordenadas por peso:")
    for (u, v, data) in aristas:
        print(f"({u}, {v}) peso = {data['weight']}")
    print()

    uf = UnionFind(G.nodes())
    mst_edges = []
    costo_total = 0

    for (u, v, data) in aristas:
        peso = data['weight']
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst_edges.append((u, v, peso))
            costo_total += peso
            print(f"Agrego arista ({u}, {v}) con peso {peso}")
            # Un árbol de expansión sobre n nodos tiene n-1 aristas
            if len(mst_edges) == len(G.nodes()) - 1:
                break
        else:
            print(f"Descarto arista ({u}, {v}) con peso {peso} (formaría ciclo)")
    print()
    print(f"Aristas seleccionadas para el árbol de {tipo} coste:")
    for (u, v, w) in mst_edges:
        print(f"({u}, {v}) peso = {w}")
    print(f"Costo total del árbol de {tipo} coste: {costo_total}\n")

    return mst_edges


def main():
    # Construir la gráfica de ejemplo
    G = construir_grafica_ejemplo()

    # Ejecutar Kruskal para mínimo coste (paso a paso en consola)
    mst_min = kruskal(G, minimo=True)

    # Ejecutar Kruskal para máximo coste (paso a paso en consola)
    mst_max = kruskal(G, minimo=False)

    # Construir las gráficas de los árboles resultantes
    H_min = nx.Graph()
    H_min.add_weighted_edges_from(mst_min)

    H_max = nx.Graph()
    H_max.add_weighted_edges_from(mst_max)

    # Posiciones fijas para que los tres diagramas sean comparables
    pos = nx.kamada_kawai_layout(G)

    # Etiquetas de pesos
    labels_full = nx.get_edge_attributes(G, "weight")
    labels_min = nx.get_edge_attributes(H_min, "weight")
    labels_max = nx.get_edge_attributes(H_max, "weight")

    # Crear tres diagramas: original, mínimo, máximo
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    # 1) Gráfica original
    axes[0].set_title("Gráfica original")
    nx.draw(
        G, pos=pos, ax=axes[0],
        with_labels=True, node_color="#bbbb22", node_size=500
    )
    nx.draw_networkx_edge_labels(G, pos, ax=axes[0], edge_labels=labels_full)

    # 2) Árbol de mínimo coste
    axes[1].set_title("Árbol de mínimo coste (Kruskal)")
    nx.draw(
        H_min, pos=pos, ax=axes[1],
        with_labels=True, node_color="#bbbb22", node_size=500
    )
    nx.draw_networkx_edge_labels(H_min, pos, ax=axes[1], edge_labels=labels_min)

    # 3) Árbol de máximo coste
    axes[2].set_title("Árbol de máximo coste (Kruskal)")
    nx.draw(
        H_max, pos=pos, ax=axes[2],
        with_labels=True, node_color="#bbbb22", node_size=500
    )
    nx.draw_networkx_edge_labels(H_max, pos, ax=axes[2], edge_labels=labels_max)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
