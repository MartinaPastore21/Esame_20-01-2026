import flet as ft


class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        # n_alb: intero maggiore di 0
        try:
            n_alb = int(self._view.txtNumAlbumMin.value)
        except ValueError:
            self._view.show_alert("Inserire un numero intero per il numero minimo di album")
            return

        if n_alb <= 0:
            self._view.show_alert("Il numero minimo di album deve essere maggiore di 0")
            return

        self._model.load_artists_with_min_albums(n_alb)
        graph = self._model.build_graph()

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Grafo creato: {graph.number_of_nodes()} nodi (artisti), {graph.number_of_edges()} archi")
        )

        # Riempio la casella a discesa (prima la svuoto, altrimenti ad ogni click si aggiungono duplicati)
        self._view.ddArtist.options.clear()
        self._view.ddArtist.value = None
        self._model.selected_artist = None
        for a in self._model._nodes:
            self._view.ddArtist.options.append(ft.dropdown.Option(text=a.name, key=a.id))

        # Abilito i controlli
        self._view.ddArtist.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False

        self._view.update_page()