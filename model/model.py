import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph() # Grafo non orientato delle stazioni
        self._lista_stazioni = None # Lista di tutte le stazioni lette dal DB
        self._dizionario_stazioni = {}



    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear() # Svuoto il grafo precedente prima di ricostruirlo

        # Carico tutte le stazioni dal DB solo la prima volta
        if self._lista_stazioni is None:
            self._lista_stazioni = DAO.read_all_stazioni()

        # Popolo il dizionario così il DAO può risalire agli oggetti Stazione dagli id
        for stazione in self._lista_stazioni:
            self._dizionario_stazioni[stazione.id] = stazione

        # Recupero solo le tratte attive fino all'anno indicato
        archi =  DAO.read_all_tratte(year, self._dizionario_stazioni)

        # Aggiungo ogni tratta come arco (e i relativi nodi collegati entrano a far parte direttamente nel grafo)
        for arco in archi:
            self.G.add_edge(arco.id_stazione1, arco.id_stazione2)

        return self.G



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        lista=[]
        # Prendo solo i nodi effettivamente presenti nel grafo (non tutte le stazioni del DB)
        for stazione in self.G.nodes():
            lista.append(stazione)

        return sorted(lista, key=lambda x: x.id)



    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        num_vicini = len(list(self.G.neighbors(node)))
        return num_vicini


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return len(list(nx.connected_components(self.G)))

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)

        b = self.get_reachable_recursive(start)


        return b


    def get_reachable_bfs_tree(self, start):
        albero = nx.dfs_tree(self.G, start) # Costruisco l'albero di visita a partire da start
        albero = list(albero) # Converto i nodi dell'albero in lista
        # Elimino dalla lista la stazione da cui parto
        albero.pop(0)
        return albero

    def get_reachable_recursive(self, start):
        visitati = set()  # Insieme che uso per tener traccia dei nodi già visitati
        elenco_nodi = []  # Lista che terrà in ordine i nodi dell'albero di visita

        def ricorsione(nodo):

            visitati.add(nodo) # Aggiungo all'insieme il nodo (stazione) in cui mi trovo
            elenco_nodi.append(nodo) # Aggiungo alla lista il nodo (stazione) in cui mi trovo
            for vicino in self.G.neighbors(nodo): # Per i nodi vicini al nodo in cui mi trovo
                if vicino not in visitati: # Se il nodo vicino che sto considerando non è ancora stato visitato
                    ricorsione(vicino) # Faccio partire la ricorsione per quel nodo vicino considerato, dal quale vedrò a sua volta i suoi vicini

        # Faccio partire la ricorsione per la prima volta col nodo di partenza
        ricorsione(start)
        # Elimino dalla lista la stazione da cui parto
        elenco_nodi.pop(0)
        return elenco_nodi