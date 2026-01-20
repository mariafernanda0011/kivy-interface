from kivy.uix.screenmanager import ScreenManager, Screen # Para gerenciar múltiplas telas
from kivy.properties import ObjectProperty # Para vincular widgets do KV ao Python
from database import DataBase # Classe de banco de dados (arquivo users.txt)
from kivy.lang import Builder # Para carregar arquivos .kv

from utils.popups import show_popup


# Carregando o arquivo .kv
kv = Builder.load_file("my.kv") # Arquivo KV com layout das telas
db = DataBase("users.txt") # Instância do banco de dados


class CreateAccountWindow(Screen):
    """
    Tela para criar uma nova conta.
    Os campos namee, email e password são vinculados
    aos TextInputs do arquivo .kv via ObjectProperty.
    """
    
    namee = ObjectProperty(None)
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    def submit(self):
        """
        Função chamada quando o usuário clica no botão 'Submit'.
        Valida os campos e adiciona o usuário no banco de dados.
        """
        
        # Verifica se o nome, email e senha são válidos
        if (
            self.namee.text == "" # Nome não pode estar vazio
            and self.email.text == "" # Email não pode estar vazio
            or self.password.text == "" # Senha não pode ser vazia
            and self.email.text.count("@") != 1 # Email deve conter '@'
            and self.email.text.count(".") == 0 # Email deve conter pelo menos um '.'
        ):
            show_popup(
                "Invalid Form. Erro 0105",
                f"Por favor, preencha todos os campos com informações válidas."
            ) # Senha inválida
            return
        
        self.manager.db.add_user(
            self.email.text,
            self.password.text,
            self.namee.text
        )

        show_popup(
            "Conta criada",
            f"Conta criada com sucesso! Bem-vindo(a), {self.namee.text}!"
        )

        self.reset()
        self.manager.current = "login"

    def login(self):
        self.reset()
        self.manager.current = "login"
    
    def reset(self):
        self.namee.text = ""
        self.email.text = ""
        self.password.text = ""
