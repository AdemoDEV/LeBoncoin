from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import Button, Static, Input
from textual.containers import Vertical

from menu.LoginAcces import LoginAcces

from database.MySQL import MySQL
from user.User import Login

DATABASE = MySQL()

class LoginScreen(Screen):
    CSS_PATCH = "menu/style/LoginScreen.tcss"
    
    def compose(self) -> ComposeResult:
        with Vertical(id="box"):
            yield Static("LOGIN")
            yield Input(placeholder="Email", id="email")
            yield Input(placeholder="Mot de passe", password=True, id="password")
            yield Button("Se connecter", id="submit")
            yield Button("Retour", id="back")
            yield Static("", id="msg")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back":
            self.app.pop_screen()
            return

        if event.button.id == "submit":
            email = self.query_one("#email", Input).value.strip()
            password = self.query_one("#password", Input).value
            msg = self.query_one("#msg", Static)
            
            if not email or not password:
                msg.update("❌ Les champs Email et Mode passe n'ont pas été remplis")
                return
            
            DATA = [email, password]
            L = Login(DATA)
            if L[0]:
                msg.update(f"Content de vous revoir Monsieur {L[1].firstname} !")
                self.app.push_screen(LoginAcces())
            else:
                msg.update(L[1])