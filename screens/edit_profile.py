from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from utils.popups import show_popup

# Tela de Editar perfil
class EditProfileWindow(Screen):
    
    namee = ObjectProperty(None)
    email = ObjectProperty(None)
    old_password = ObjectProperty(None)
    new_password = ObjectProperty(None)

    # Função para preencher as labels com as informações do usuário
    def on_enter(self):
        """
        Preenche os campos com os dados atuais
        """
        password, name, created = self.manager.db.get_user(
            self.manager.current_user
        )
        self.namee.text = name
        self.email.text = self.manager.current_user

    # Função para salvar as alterações feitas 
    def save_changes(self):
        """
        Salva as alterações do usuário
        """
        
        # Confirma senha antiga
        if not self.manager.db.check_password(
            self.manager.current_user, 
            self.old_password.text
        ):
            show_popup("Erro 0102", 
                       "Informe sua senha atual para salvar as alterações.")
            return

        if not self.namee.text or not self.email.text:
            self.show_popup("Erro 0103",
                            "Nome e email não podem ficar vazios.")
            return

        new_password = (
            self.new_password.text
            if self.new_password.text != ""
            else self.manager.db.get_user(self.manager.current_user)[0]
        )

        self.manager.db.update_user(
            self.manager.current_user,
            self.email.text,
            new_password,
            self.namee.text
        )

        self.manager.current_user = self.email.text
        self.clear_fields()
        self.manager.current = "main"

    def cancel(self):
        self.clear_fields()
        self.manager.current = "main"

    def clear_fields(self):
        self.old_password.text = ""
        self.new_password.text = ""
        