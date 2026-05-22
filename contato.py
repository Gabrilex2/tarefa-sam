from detetime import date

class Contato:
    __slots__ = ("_nome", "_telefone", "_datanasc", "_email")

 def __init__(self, nome, telefone, datanasc, email):
        self.nome = nome
        self.telefone = telefone
        self.datanasc = datanasc
        self.email = email
 @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        self._nome = valor

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, valor):
        self._telefone = valor

    @property
    def datanasc(self):
        return self._datanasc

    @datanasc.setter
    def datanasc(self, valor):
        if not isinstance(valor, date):
            raise ValueError("Data de nascimento deve ser datetime.date")
        self._datanasc = valor

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        self._email = valor

    def __str__(self):
        return (
            f"Nome: {self.nome}\n"
            f"Telefone: {self.telefone}\n"
            f"Data de nascimento: {self.datanasc.strftime('%d/%m/%Y')}\n"
            f"E-mail: {self.email}"
        )