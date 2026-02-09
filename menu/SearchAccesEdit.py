from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.containers import Vertical
from menu.ArticleCard import ArticleCard


class SearchView(Vertical):

    def compose(self) -> ComposeResult:
        yield Static("🔎 Rechercher un article", classes="title")
        yield Input(placeholder="Rechercher...", id="search_input")

        yield Static("Résultats", classes="section")

        yield ArticleCard(1, "PS5 neuve sous scellé", 500, "Bruxelles", "ps5.jpg")
        yield ArticleCard(2, "PS5 original", 400, "Liège", "ps5_2.jpg")
        yield ArticleCard(3, "PS5 Digital", 350, "Namur", "ps5_3.jpg")

