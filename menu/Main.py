from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import Button, Static, Input
from textual.containers import Vertical
from menu.LoginScreen import LoginScreen
from menu.MainScreen import MainScreen

class LeBonCoinMenu(App):
    CSS = """
Screen { align: center middle; background: #0f172a; }

#box { width: 90; height: 40; align: center middle; background: #0b1220; border: round #24324a; padding: 1 2; }

Static { text-align: center; margin-bottom: 1; }
Input { width: 100%; margin: 1 0; }
Button { width: 100%; margin: 1 0; }
#msg { margin-top: 1; text-align: center; }

#layout { height: 1fr; }

#sidebar {
    width: 30;
    background: #111c33;
    border: round #24324a;
    padding: 1 1;
}

#content {
    width: 1fr;
    height: 1fr;
    background: #0b1220;
    border: round #24324a;
    padding: 2 4;
    overflow-y: auto;
}

.navbtn { width: 100%; margin: 1 0; }
.danger { width: 100%; margin-top: 2; }

.title { text-style: bold; color: #67e8f9; margin-bottom: 2; }

.subtitle { text-style: bold; color: #a5b4fc; margin-top: 1; margin-bottom: 1; text-align: left; }

.section {
    text-style: bold;
    color: #38bdf8;
    margin-top: 2;
    margin-bottom: 1;
    text-align: left;
}

.row {
    margin-bottom: 1;
    height: auto;
}

.row Static {
    width: 22;
    text-align: left;
    color: #94a3b8;
}

.row Input {
    width: 1fr;
}

.line { text-align: left; margin: 0 0 1 0; color: #e5e7eb; }

.result { text-align: left; margin: 0 0 1 0; color: #d1d5db; }

.stat {
    text-align: left;
    margin: 0 0 1 0;
    color: #cbd5e1;
}

Button.-success {
    background: #16a34a;
    color: white;
}

Button.-error {
    background: #be123c;
    color: white;
}

Input {
    border: round #1e293b;
    background: #111827;
    color: #e5e7eb;
}

Input:focus {
    border: round #38bdf8;
}

.card {
    border: round #24324a;
    padding: 1 2;
    margin-bottom: 1;
    background: #111827;
}

.card:hover {
    border: round #38bdf8;
}

.image {
    width: 18;
    height: 8;
    background: #1e293b;
    content-align: center middle;
}

.card_title {
    text-style: bold;
    text-align: left;
    color: #e5e7eb;
}

.card_price {
    color: #22c55e;
    text-style: bold;
    text-align: left;
}

.card_location {
    color: #94a3b8;
    text-align: left;
}

.detail_left {
    width: 3fr;
    padding-right: 6;
}

.detail_right {
    width: 1fr;
    background: #111827;
    border: round #1f2937;
    padding: 3 4;
}

.detail_image {
    height: 22;
    border: round #1f2937;
    background: #111827;
    content-align: center middle;
    margin-bottom: 2;
}

.detail_title {
    text-style: bold;
    color: #ffffff;
    margin-bottom: 1;
    text-align: left;
}

.detail_price {
    color: #f97316;
    text-style: bold;
    margin-bottom: 1;
    text-align: left;
}

.detail_location {
    color: #9ca3af;
    margin-bottom: 2;
    text-align: left;
}

.detail_desc {
    background: #0f172a;
    border: round #1f2937;
    padding: 3 4;
    color: #e5e7eb;
    text-align: left;
}

#actions Button {
    height: 3;
    margin-top: 1;
    border: none;
}

#actions Button.-success {
    background: #f97316;
    color: white;
    text-style: bold;
}

#actions Button.-primary {
    background: #2563eb;
    color: white;
}

#actions Button.-default {
    background: #1f2937;
}

#seller_card {
    background: #f8fafc;
    border: round #e2e8f0;
    padding: 4 5;
    color: #0f172a;
}

#seller_card:hover {
    border: round #f97316;
}

.seller_avatar {
    background: #3b82f6;
    color: white;
    text-style: bold;
    height: 5;
    width: 5;
    content-align: center middle;
    border: round;
    margin-bottom: 1;
}

.seller_name {
    text-style: bold;
    color: #0f172a;
}

.seller_rating {
    color: #f97316;
}

.seller_status {
    color: #64748b;
    margin-bottom: 2;
}

.btn_primary {
    background: #ea580c;
    color: white;
    text-style: bold;
}

.btn_primary:hover {
    background: #f97316;
}

.btn_outline {
    background: #f1f5f9;
    border: round #cbd5e1;
    color: #0f172a;
}

.btn_outline:hover {
    border: round #ea580c;
}

.btn_dark {
    background: #1e3a5f;
    color: white;
}

.btn_dark:hover {
    background: #1e40af;
}

.btn_back {
    background: transparent;
    color: #64748b;
}

.badge_secure {
    background: #16a34a;
    color: white;
    padding: 0 1;
    width: auto;
    text-align: left;
    margin-bottom: 1;
}

.badge_views {
    color: #94a3b8;
    margin-bottom: 2;
    text-align: left;
}

.thumb_container {
    margin-bottom: 3;
}

.thumb {
    width: 10;
    height: 4;
    background: #1f2937;
    border: round #334155;
    content-align: center middle;
    margin-right: 1;
}

.thumb:hover {
    border: round #f97316;
}


"""
    def on_mount(self) -> None:
        self.push_screen(MainScreen())