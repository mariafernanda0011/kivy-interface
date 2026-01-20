from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from utils.popups import show_popup


# Tela de login
class LoginWindow(Screen):
    """
    Tela de login. Campos vinculados ao KV via ObjectProperty.
    """
    
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    # Função para fazer login no sistema
    def loginBtn(self):
        """
        Função chamada ao clicar no botão de login.
        Valida o usuário no banco de dados.
        """
        if self.manager.db.validate(self.email.text, self.password.text):
            # Se login válido, define usuário atual na tela principal
            self.manager.current_user = self.email.text
            self.reset() # Chama a função para limpar os campos
            self.manager.current = "main" # Troca para a tela principal
        else:
            show_popup(
                "Erro 0101",
                "Email ou senha inválidos."
            ) # Login inválido, mostra popup

    # Função para entrar na tela de criar contas
    def createBtn(self):
        """
        Função chamada ao clicar no botão de criar conta.
        Vai para a tela de criação de conta.
        """
        self.reset()
        self.manager.current = "create" 

    # Função para limpar os campos da tela
    def reset(self):
        """
        Limpa os campos de login
        """
        self.email.text = ""
        self.password.text = ""
