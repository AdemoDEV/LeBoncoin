from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static, Button


class ArticleDetailScreen(Screen):

    def __init__(self, title, price, location, image_path):
        super().__init__()
        self.title = title
        self.price = price
        self.location = location
        self.image_path = image_path

    def compose(self) -> ComposeResult:

        with Horizontal(id="detail_layout"):

            with Vertical(classes="detail_left"):

                yield Static(f"[Image principale: {self.image_path}]", classes="detail_image", id="main_image")

                yield Static("🔒 Paiement sécurisé", classes="badge_secure")
                yield Static("👁 124 vues", classes="badge_views")

            with Horizontal(classes="thumb_container"):
                yield Static("img1", classes="thumb")
                yield Static("img2", classes="thumb")
                yield Static("img3", classes="thumb")

                yield Static(self.title, classes="detail_title")
                yield Static(f"{self.price} €", classes="detail_price")
                yield Static(f"📍 {self.location}", classes="detail_location")

                yield Static("Description complète de l’article ici...", classes="detail_desc")

                yield Static("🛡 Protection acheteur", classes="protection_title")
                yield Static("• Paiement sécurisé\n• Remboursement en cas de problème\n• Assistance dédiée", classes="protection_box")

            with Vertical(classes="detail_right", id="seller_card"):

                yield Static("S", classes="seller_avatar")
                yield Static("Sofian", classes="seller_name")
                yield Static("⭐ 5.0 (12 avis)", classes="seller_rating")
                yield Static("🟢 Actif il y a 1 heure", classes="seller_status")

                yield Button("Acheter", classes="btn_primary")
                yield Button("Faire une offre", classes="btn_outline")
                yield Button("Contacter", classes="btn_dark")
                yield Button("Retour", id="retour_recherche", classes="btn_back")



    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "retour_recherche":
            self.app.pop_screen()
