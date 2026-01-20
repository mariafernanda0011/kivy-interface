import datetime

class DataBase:
    def __init__(self, filename):
        self.filename = filename
        self.users = None
        self.file = None
        self.load()
        
    def load(self):
        self.users = {}
        with open (self.filename, "r") as file:
            for line in file:
                
                data = line.strip().split(";")
                
                if len(data) != 4:
                    continue # Ignorar linhas inválidas/vazias 
                
                email, password, name, created = data
                self.users[email] = (password, name, created)

    def get_user(self, email):
        if email in self.users:
            return self.users[email]
        else:
            return -1
        
    def add_user(self, email, password, name):
        if email.strip() not in self.users:
            self.users[email.strip()] = (password.strip(), name.strip(), DataBase.get_date()) 
            self.save()
            return 1
        else:
            print("Esse email já existe.")
            return -1
    
    def validate(self, email, password):
        if self.get_user(email) != -1:
            return self.users[email][0] == password
        else:
            return False
        
    def save(self):
        with open(self.filename, "w") as f:
            for user in self.users:
                f.write(user + ";" + self.users[user][0] + ";" + self.users[user][1] + ";" + self.users[user][2] + "\n")    
    
    def delete_user(self, email):
        """
        Remove o usuário do dicionário e salva o arquivo
        """
        if email in self.users:
            del self.users[email]
            self.save()
            return True
        return False
    
    
    def check_password(self, email, password):
        """
        Verifica se a senha informada é a atual
        """
        if email in self.users:
            return self.users[email][0] == password
        return False

    def update_user(self, old_email, new_email, new_password, new_name):
        """
        Atualiza os dados do usuário
        """
        if old_email in self.users:
            created = self.users[old_email][2]
            del self.users[old_email]

            self.users[new_email] = (new_password, new_name, created)
            self.save()
            return True
        return False
          
    @staticmethod
    def get_date():
        return datetime.datetime.now().strftime("%d-%m-%Y / %H:%M:%S")
