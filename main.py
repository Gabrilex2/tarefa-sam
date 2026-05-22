from datetime import date
from contato import Contato
from contato_emergencia import ContatoEmergencia
from evento import Evento
from agenda import Agenda


def ler_data(mensagem):
    try:
        dia, mes, ano = map(int, input(mensagem).split("/"))
        return date(ano, mes, dia)
    except ValueError:
        print("Data inválida. Use dd/mm/aaaa.")
        return None


def criar_contato():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    datanasc = ler_data("Data de nascimento (dd/mm/aaaa): ")
    if datanasc is None:
        return

    email = input("E-mail: ")

    contato = Contato(nome, telefone, datanasc, email)
    Agenda.adicionar_contato(contato)
    print("Contato criado com sucesso!")


def criar_contato_emergencia():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    datanasc = ler_data("Data de nascimento (dd/mm/aaaa): ")
    if datanasc is None:
        return

    email = input("E-mail: ")

    contato = ContatoEmergencia(nome, telefone, datanasc, email)
    Agenda.adicionar_contato(contato)
    print("Contato de emergência criado com sucesso!")


def listar_contatos():
    contatos = Agenda.contatos()

    if not contatos:
        print("Nenhum contato cadastrado.")
        return

    for i, contato in enumerate(contatos):
        print(f"\nContato {i + 1}")
        print(contato)


def editar_contato():
    listar_contatos()

    try:
        indice = int(input("Digite o número do contato para editar: ")) - 1
        contato = Agenda.contatos()[indice]

        contato.nome = input("Novo nome: ")
        contato.telefone = input("Novo telefone: ")

        nova_data = ler_data("Nova data de nascimento (dd/mm/aaaa): ")
        if nova_data is not None:
            contato.datanasc = nova_data

        contato.email = input("Novo e-mail: ")

        print("Contato editado com sucesso!")

    except (ValueError, IndexError):
        print("Contato inválido.")


def criar_evento():
    contatos = Agenda.contatos()

    if not contatos:
        print("Cadastre um contato antes de criar um evento.")
        return

    descricao = input("Descrição do evento: ")

    data_inicio = ler_data("Data de início (dd/mm/aaaa): ")
    if data_inicio is None:
        return

    data_fim = ler_data("Data de fim (dd/mm/aaaa): ")
    if data_fim is None:
        return

    listar_contatos()

    try:
        indice = int(input("Escolha o número do contato associado: ")) - 1
        contato = contatos[indice]

        evento = Evento(descricao, data_inicio, data_fim, contato)
        Agenda.adicionar_evento(evento)

        print("Evento criado com sucesso!")

    except (ValueError, IndexError):
        print("Contato inválido.")


def listar_eventos():
    eventos = Agenda.eventos()

    if not eventos:
        print("Nenhum evento cadastrado.")
        return

    for i, evento in enumerate(eventos):
        print(f"\nEvento {i + 1}")
        print(evento.get_informacoes())


def menu():
    while True:
        print("""
====== AGENDA TELEFÔNICA ======

1 - Criar contato
2 - Editar contato
3 - Listar contatos
4 - Criar contato de emergência
5 - Criar evento
6 - Listar eventos
0 - Sair
""")

        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                criar_contato()
            case "2":
                editar_contato()
            case "3":
                listar_contatos()
            case "4":
                criar_contato_emergencia()
            case "5":
                criar_evento()
            case "6":
                listar_eventos()
            case "0":
                print(f"Total de eventos criados: {Evento.get_total_eventos()}")
                print("Saindo...")
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    menu()