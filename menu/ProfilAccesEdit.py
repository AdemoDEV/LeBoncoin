from textual.app import ComposeResult
from textual.widgets import Input, Button, Static
from textual.containers import Vertical


class EditProfileView(Vertical):

    def compose(self) -> ComposeResult:
        yield Static("✏ Modifier Profil", classes="title")

        yield Input(placeholder="Nouveau nom")
        yield Input(placeholder="Nouveau prénom")
        yield Input(placeholder="Nouvel email")
        yield Input(placeholder="Nouveau mot de passe", password=True)

        yield Button("Enregistrer", id="save", variant="success")
