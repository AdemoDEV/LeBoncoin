from textual.app import ComposeResult
from textual.widgets import Input, Static, Button
from textual.containers import Vertical, Horizontal
from textual.widget import Widget
from textual.reactive import reactive
from textual import events
from menu.ArticleDetails import ArticleDetailScreen


class ArticleCard(Vertical):

    article_id = reactive(None)

    def __init__(self, article_id, title, price, location, image_path):
        super().__init__(classes="card")
        self.article_id = article_id
        self.title = title
        self.price = price
        self.location = location
        self.image_path = image_path

    def compose(self) -> ComposeResult:
        with Horizontal():
            yield Static(f"[Image: {self.image_path}]", classes="image")
            with Vertical():
                yield Static(self.title, classes="card_title")
                yield Static(f"{self.price} €", classes="card_price")
                yield Static(self.location, classes="card_location")

    def on_click(self):
        self.app.push_screen(
            ArticleDetailScreen(
                self.title,
                self.price,
                self.location,
                self.image_path
            )
        )
