from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import Button, Static, Input
from textual.containers import Vertical
from menu.LoginScreen import LoginScreen

class MainScreen(Screen):
    def compose(self) -> ComposeResult:
        with Vertical(id="box"):
            yield Static("BIENVENUE SUR LEBONCOIN")
            yield Button("Se Connecter", id="login")
            yield Button("S'inscrire", id="register")
            yield Button("Quit", id="quit")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "login":
            self.app.push_screen(LoginScreen())
        if event.button.id == "register":
            self.app.push_screen(LoginScreen())
        elif event.button.id == "quit":
            self.app.exit()