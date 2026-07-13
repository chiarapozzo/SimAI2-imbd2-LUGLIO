import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._nodes = []
        self._idMap = {}


    def get_generi(self):
        return DAO.getGenres()

    def buildGraph(self, genre, duration):
        self._graph.clear()
        self._nodes = DAO.getAllNodes(genre, duration)

        for n in self._nodes:
            self._idMap[n.id] = n
        self._graph.add_nodes_from(self._nodes)

        archi = DAO.getAllEdges(genre, duration)

        for id1, id2, peso in archi:

            m1 = self._idMap[id1]
            m2 = self._idMap[id2]

            self._graph.add_edge(m1, m2, weight=peso)

    def getNumNodes(self):
        return len(self._nodes)
    def getNumEdges(self):
        return len(self._graph.edges)

    def getTopGrado(self):
        # self._graph.degree restituisce tuple (nodo, grado). Ordino in base al grado (x[1])
        top_nodo = sorted(self._graph.degree(weight='peso'), key=lambda x: x[1], reverse=True)[:1]
        return top_nodo

        #self._graph.degree (senza niente): Conta solo quanti archi partono da un nodo (es. 3 archi = grado 3).
        #self._graph.degree(weight='weight'): Dice a NetworkX: "Non contare gli archi, ma vai a leggere
        # il valore numerico che ho salvato dentro la parola 'weight' e fammi la somma". Se un nodo ha
        # 3 archi con pesi 5, 2 e 3, questo comando ti restituirà 10 anziché 3. Ed è esattamente la
        # "somma dei pesi degli archi incidenti" richiesta

    def getIsolatedMovies(self):
        """
        Ritorna una lista contenente tutti gli oggetti Film (nodi)
        che non hanno alcun arco collegato (grado = 0).
        """
        # nx.isolates restituisce un iteratore con tutti i nodi isolati.
        # Lo convertiamo direttamente in una lista di Python.
        nodi_isolati = list(nx.isolates(self._graph))

        # Opzionale: se la consegna dell'esame richiede che siano in ordine alfabetico
        # nodi_isolati.sort(key=lambda x: x.title)

        return nodi_isolati

        #un'alternativa se dimentico il compando di nx
        # nodi_isolati = []
        #for nodo in self._grafo.nodes():
            #if self._grafo.degree(nodo) == 0:
               # nodi_isolati.append(nodo)
        #return nodi_isolati



