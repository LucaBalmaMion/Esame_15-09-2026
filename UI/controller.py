from operator import itemgetter

import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        try:
            soglia = int(self._view.txtNumVoliMinimo.value)
            if soglia <= 0:
                self._view.show_alert('inserisci un intero maggiore di 0')
                return
            self._model.crea_grafo(soglia)
            nodi, archi = self._model.get_number_of_nodes_and_edges()
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {nodi} nodi, {archi} archi"))
            self._view.ddStatoPartenza.disabled = False
            self._view.btnStatiRaggiungibili.disabled = False
            self._view.txtNumStati.disabled = False
            self._view.btnCercaItinerario.disabled = False
            self.popola_dropdown()
            self._view.update_page()

        except ValueError:
            self._view.show_alert('inseriro un valore numerico intero')
            return

    def popola_dropdown(self):
        dd = self._view.ddStatoPartenza
        dd.options.clear()
        nodi = self._model.get_nodes()
        for nodo in nodi:
            dd.options.append(ft.DropdownOption(nodo, nodo))

    def handle_statiRaggiungibili(self, e):
       stati_raggiungibili = self._model.find_near_states(self._view.ddStatoPartenza.value)
       self._view.txt_result.controls.clear()
       self._view.txt_result.controls.append(ft.Text(f"Stati raggiungibili da {self._view.ddStatoPartenza.value}"))
       ordinata = []
       for stato in stati_raggiungibili:
           ordinata.append([stato, self._model._grafo[self._view.ddStatoPartenza.value][stato]['peso']])
       for el in sorted(ordinata, key=itemgetter(1), reverse=True):
           self._view.txt_result.controls.append(ft.Text(f"{el[0]} - {el[1]} voli"))
       self._view.update_page()

    def handle_cerca_itinerario(self, e):
        try:
            nodi, archi = self._model.get_number_of_nodes_and_edges()
            numero_stati = int(self._view.txtNumStati.value)
            if nodi > 6:
                if numero_stati < 3 or numero_stati > 6:
                    self._view.show_alert(f'inserire un valore intero compreso tra 3 e {6}')
                    return
            elif nodi < 3:
                self._view.show_alert(f'I nodi sono troppi pochi per un itinerario circolare')
                return
            elif nodi == 3:
                if numero_stati != 3:
                    self._view.show_alert(f'Puoi inserire solo il numero 3')
                    return
            else:
                if numero_stati < 3 or numero_stati > nodi:
                    self._view.show_alert(f'inserire un valore intero compreso tra 3 e {nodi}')
                    return
            stato_iniziale = self._view.ddStatoPartenza.value
            percorso, costo = self._model.ricerca_percorso_migliore(stato_iniziale, numero_stati)
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Itinerario circolare migliore:"))
            for i in range(0, len(percorso)):
                if i == len(percorso) - 1:
                    self._view.txt_result.controls.append(ft.Text(f"{percorso[i]} -> {percorso[0]}: {self._model._grafo[percorso[i]][percorso[0]]['peso']} voli"))
                else:
                    self._view.txt_result.controls.append(ft.Text(f"{percorso[i]} -> {percorso[i+1]}: {self._model._grafo[percorso[i]][percorso[i + 1]]['peso']} voli"))
            self._view.txt_result.controls.append(ft.Text(f"Punteggio complessivo: {costo}"))
            self._view.update_page()
        except ValueError:
            self._view.show_alert('inserire un valore numerico intero')

        except TypeError:
            self._view.show_alert('nessun percorso trovato')



