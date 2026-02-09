from textual.app import ComposeResult
from textual.widgets import Static, Input, Button
from textual.containers import Vertical, Horizontal


class ProfileAcces(Vertical):

    def compose(self) -> ComposeResult:

        yield Static("👤 Mon Profil", classes="title")

        # ========================
        # INFORMATIONS PERSONNELLES
        # ========================

        yield Static("Informations personnelles", classes="section")

        with Horizontal(classes="row"):
            yield Static("Nom")
            yield Input(value="Dupont", id="lastname")

        with Horizontal(classes="row"):
            yield Static("Prénom")
            yield Input(value="Jean", id="firstname")

        with Horizontal(classes="row"):
            yield Static("Email")
            yield Input(value="jean@email.com", id="email")

        with Horizontal(classes="row"):
            yield Static("Téléphone")
            yield Input(value="+32 000 00 00 00", id="phone")

        # ========================
        # ADRESSE
        # ========================

        yield Static("Adresse", classes="section")

        with Horizontal(classes="row"):
            yield Static("Rue")
            yield Input(placeholder="Rue...", id="street")

        with Horizontal(classes="row"):
            yield Static("Ville")
            yield Input(placeholder="Ville...", id="city")

        with Horizontal(classes="row"):
            yield Static("Code postal")
            yield Input(placeholder="1000", id="zip")

        # ========================
        # SÉCURITÉ
        # ========================

        yield Static("Sécurité", classes="section")

        with Horizontal(classes="row"):
            yield Static("Nouveau mot de passe")
            yield Input(password=True, id="new_password")

        with Horizontal(classes="row"):
            yield Static("Confirmer mot de passe")
            yield Input(password=True, id="confirm_password")

        # ========================
        # STATISTIQUES
        # ========================

        yield Static("Statistiques du compte", classes="section")

        yield Static("📦 Annonces publiées : 12", classes="stat")
        yield Static("⭐ Note moyenne : 4.8/5", classes="stat")
        yield Static("💬 Messages envoyés : 34", classes="stat")
        yield Static("📅 Inscrit depuis : 2025", classes="stat")

        # ========================
        # ACTIONS
        # ========================

        yield Static("Actions", classes="section")

        yield Button("💾 Enregistrer les modifications", id="save_profile", variant="success")
        yield Button("🗑 Supprimer mon compte", id="delete_account", variant="error")

        yield Static("", id="msg")

