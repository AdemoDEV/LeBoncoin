from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Button

from menu.ProfilAcces import ProfileAcces
from menu.ProfilAccesEdit import EditProfileView
from menu.SearchAccesEdit import SearchView


class LoginAcces(Screen):
    def compose(self) -> ComposeResult:
        yield Header()

        with Horizontal():
            with Vertical(id="sidebar"):
                yield Button("Mon Profil", id="btn_profile")
                yield Button("Modifier Profil", id="btn_edit")
                yield Button("Rechercher Articles", id="btn_search")
                yield Button("Déconnexion", id="btn_logout", variant="error")

            with Vertical(id="content"):
                yield ProfileAcces()

        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        content = self.query_one("#content")

        content.remove_children()

        if event.button.id == "btn_profile":
            content.mount(ProfileAcces())

        elif event.button.id == "btn_edit":
            content.mount(EditProfileView())

        elif event.button.id == "btn_search":
            content.mount(SearchView())
