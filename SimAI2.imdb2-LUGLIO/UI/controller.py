import flet as ft


class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def fillDDGenere(self):
        generi = self._model.get_generi()

        for g in generi:
            self._view._ddGenere.options.append(ft.dropdown.Option(g))
        self._view._page.update()


    def handleCreaGrafo(self, e):
        genere = self._view._ddGenere.value

        if genere is None:
            self._view.create_alert("Selezionare un genere dal menu a tendina!")
            return


        str_durata = self._view._txtDurata.value
        if str_durata is None:
            self._view.create_alert("Attenzione: inserisci un valore valido!")
            return

        try:
            durata = int(str_durata)
        except ValueError:
            self._view.create_alert("Attenzione: la durata deve essere un numero intero!")
            return

        self._model.buildGraph(genere, durata)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato correttamente: "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.getNumNodes()} "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.getNumEdges()} "))

        self._view._btnAnalisi.disabled = False
        self._view._page.update()


    def handleAnalisi(self, e):
        bestFilm = self._model.getTopGrado()
        self._view.txt_result.controls.append(ft.Text(f"Artista con grado massimo:  "))
        for u, grado in bestFilm:
            self._view.txt_result.controls.append(ft.Text(f"{u}  : grado : {grado}"))
        self._view._page.update()

        film_isolati = self._model.getIsolatedMovies()

        self._view.txt_result.controls.append(ft.Text(f"Elenco film isolati (Totale: {len(film_isolati)})"))

        for f in film_isolati:
            self._view.txt_result.controls.append(ft.Text(f))


        self._view.update_page()