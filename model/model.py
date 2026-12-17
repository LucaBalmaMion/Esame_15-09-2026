import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._grafo = nx.DiGraph()
        self.lista_stati = []
        self.lista_connessioni = []
        self.best_percorso = None
        self.best_costo = None

    def creazione_liste(self):
        if self.lista_stati == []:
            self.lista_stati = DAO.get_all_states()
        if self.lista_connessioni == []:
            self.lista_connessioni = DAO.get_all_connections()

    def crea_grafo(self, soglia):
        self.creazione_liste()
        self._grafo.clear()
        insieme_sopra_soglia = set()
        for el in self.lista_stati:
            if el.numero_voli_partiti >= soglia:
                insieme_sopra_soglia.add(el.nome)


        for connessione in self.lista_connessioni:
            if connessione['stato_partenza'] in insieme_sopra_soglia and connessione['stato_arrivo'] in insieme_sopra_soglia:
                self._grafo.add_edge(connessione['stato_partenza'], connessione['stato_arrivo'], peso = connessione['numero_voli'])

    def get_number_of_nodes_and_edges(self):
        return self._grafo.number_of_nodes(), self._grafo.number_of_edges()

    def find_near_states(self, state):
        return self._grafo.neighbors(state)

    def get_nodes(self):
        return self._grafo.nodes()

    def ricerca_percorso_migliore(self, stato_iniziale, numero_stati):
        self.best_percorso = None
        self.best_costo = None
        self.ricorsione(stato_iniziale, stato_iniziale, numero_stati, [stato_iniziale], 0)
        return self.best_percorso, self.best_costo

    def ricorsione(self, nodo_iniziale, nodo_corrente, numero_stati, sequenza_parziale, costo):
        if len(sequenza_parziale) >= numero_stati:
            if nodo_iniziale in self._grafo.neighbors(nodo_corrente):
                if self.best_costo is None or costo + self._grafo[nodo_corrente][nodo_iniziale]['peso'] > self.best_costo:
                    self.best_costo = costo + self._grafo[nodo_corrente][nodo_iniziale]['peso']
                    self.best_percorso = list(sequenza_parziale)
            return
        for nodo in self._grafo.neighbors(nodo_corrente):
            if nodo not in sequenza_parziale:
                sequenza_parziale.append(nodo)
                self.ricorsione(nodo_iniziale, nodo, numero_stati, sequenza_parziale, costo + self._grafo[nodo_corrente][nodo]['peso'])
                sequenza_parziale.pop()







