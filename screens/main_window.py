from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from utils.popups import show_popup


# Tela principal do usuário
class MainWindow(Screen):
    """
    Tela principal após o login.
    Exibe nome, email e data de criação do usuário.
    """
    
    n = ObjectProperty(None) # Label para o nome do usuário
    created = ObjectProperty(None) # Label para data de criação
    email = ObjectProperty(None) # Label para email
    
    # Função para mostrar os dados do usuário 
    def on_enter(self):
        """
        Função chamada automaticamente quando a tela é exibida.
        Preenche os Labels com os dados do usuário logado.
        """
        password, name, created = self.manager.db.get_user(
            self.manager.current_user
        )
        
        self.n.text = "Nome de usuário: " + name
        self.email.text = "Email: " + self.manager.current_user
        self.created.text = "Criado em " + created
    
    # Função para sair da tela principal
    def logOut(self):
        """
        Função chamada ao clicar em 'Sair'. Volta para login.
        """
        self.manager.current_user = ""
        self.manager.current = "login"


    # Função para deletar usuário
    def deleteBtn(self):
        """
        Abre popup de confirmação antes de deletar o usuário
        """
        layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        layout.add_widget(Label(
            text="Tem certeza que deseja deletar sua conta?\nEssa ação não pode ser desfeita.",
            halign="center"
        ))

        buttons = BoxLayout(spacing=10, size_hint_y=None, height=40)

        btn_cancel = Button(text="Cancelar")
        btn_delete = Button(text="Deletar", background_color=(1, 0, 0, 1))

        buttons.add_widget(btn_cancel)
        buttons.add_widget(btn_delete)
        layout.add_widget(buttons) # Adiciona layout dos botões

        # Popup de confirmação de exclusão
        popup = Popup(
            title="Confirmar exclusão",
            content=layout,
            size_hint=(None, None),
            size=(450, 220),
            auto_dismiss=False
        )

        btn_cancel.bind(on_release=popup.dismiss)
        btn_delete.bind(on_release=lambda *_: self.confirm_delete(popup))

        popup.open()
        
    # Função para deletar o usuário
    def confirm_delete(self, popup):
        """
        Deleta o usuário após confirmação
        """
        self.manager.db.delete_user(self.manager.current_user)
        popup.dismiss()
        show_popup("Conta deletada",
                   "Sua conta foi removida com sucesso."
        )
        self.manager.current_user = ""
        self.manager.current = "login"  