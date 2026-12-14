import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._artists_dictionary = {}
        self._nodes = []
        self._artists_list = DAO.get_all_artists()
        for a in self._artists_list:
            self._artists_dictionary[a.id] = a

    def load_artists_with_min_albums(self, min_albums):
        self._nodes = DAO.get_artists_with_min_albums(min_albums, self._artists_dictionary)

    def build_graph(self):
        self._graph.clear()
        self._graph.add_nodes_from(self._nodes)

        connections = DAO.get_edges(self._artists_dictionary)
        for c in connections:
            # La query restituisce le coppie di tutti gli artisti: tengo solo quelle tra i nodi del grafo
            if c.artist1 in self._graph and c.artist2 in self._graph:
                self._graph.add_edge(c.artist1, c.artist2, weight=c.n_genres)
        return self._graph

