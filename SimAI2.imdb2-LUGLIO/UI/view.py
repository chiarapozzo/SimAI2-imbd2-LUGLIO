import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Analisi Filmografia"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._page.bgcolor = "#ebf4f4"
        self._page.window_height = 600
        self._page.window_width = 1000

        # controller
        self._controller = None

        # graphical elements
        self._title = None
        self._ddGenere = None
        self._txtDurata = None
        self._btnCreaGrafo = None
        self._btnAnalisi = None
        self.txt_result = None

    def load_interface(self):
        # Titolo
        self._title = ft.Text("Analisi Filmografia (Versione Bilanciata)", color="blue", size=24, weight="bold")
        self._page.controls.append(self._title)

        # Riga 1: Input utente (Punto 1.1 e 1.2)
        self._ddGenere = ft.Dropdown(label="Genere", width=300)
        self._txtDurata = ft.TextField(label="Durata minima (es. 100)", width=200)
        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo", on_click=self._controller.handleCreaGrafo)

        row1 = ft.Row([self._ddGenere, self._txtDurata, self._btnCreaGrafo], alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row1)

        # Riga 2: Analisi del grafo (Punto 1.d)
        self._btnAnalisi = ft.ElevatedButton(text="Analisi", on_click=self._controller.handleAnalisi, disabled=True)

        row2 = ft.Row([self._btnAnalisi], alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row2)

        # Risultati
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=False)
        self._page.controls.append(self.txt_result)

        self._page.update()

        # Popolo la tendina dei generi all'avvio
        self._controller.fillDDGenere()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()