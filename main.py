from kivy.app import App # Classe base do aplicativo Kivy
from kivy.lang import Builder 
from kivy.uix.screenmanager import ScreenManager
from database import DataBase # Sua classe de banco de dados (arquivo users.txt)
from screens import (
    LoginWindow,
    CreateAccountWindow,
    MainWindow,
    EditProfileWindow,
)

# Gerenciador das telas
class WindowManager(ScreenManager):
    """
    Gerencia todas as telas do aplicativo.
    Troca de telas via sm.current = "nome_da_tela"
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = DataBase("users.txt")
        self.current_user = ""
        
class MyMainApp(App):
    def build(self):
        Builder.load_file("my.kv")

        sm = WindowManager()
        sm.add_widget(LoginWindow(name="login"))
        sm.add_widget(CreateAccountWindow(name="create"))
        sm.add_widget(MainWindow(name="main"))
        sm.add_widget(EditProfileWindow(name="edit"))

        sm.current = "login"
        return sm

if __name__ == "__main__":
    MyMainApp().run()
