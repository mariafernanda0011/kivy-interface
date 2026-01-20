from kivy.uix.popup import Popup # Para exibir mensagens em popups
from kivy.uix.label import Label # Rótulo de texto usado em popups

# Função para mostrar os Popups
def show_popup(title, msg):
    Popup(
        title = title,
        content = Label(
            text = msg,
            halign = "center",
            valign = "middle"
        ),
        size_hint = (None, None),
        size = (450, 200),
    ).open()
