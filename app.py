import json
import os

ARQUIVO = "filmes.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)

def listar(lista):
    if not lista:
        print("Nenhum filme cadastrado.")
        return
    for filme in lista:
        print(f"ID: {filme['id']} | Nome: {filme['nome']} | Gênero: {filme['genero']} | Ano: {filme['ano']}")

def criar(lista):
    nome = input("Nome do filme: ").strip()
    genero = input("Gênero: ").strip()
    ano = input("Ano: ").strip()

    if nome == "" or genero == "" or ano == "":
        print("Todos os campos são obrigatórios.")
        return

    novo_id = len(lista) + 1
    filme = {"id": novo_id, "nome": nome, "genero": genero, "ano": ano}
    lista.append(filme)
    salvar(lista)
    print("Filme cadastrado com sucesso!")

def ler(lista):
    try:
        id_busca = int(input("Digite o ID do filme: "))
        for filme in lista:
            if filme["id"] == id_busca:
                print(filme)
                return
        print("ID não encontrado.")
    except ValueError:
        print("Digite um número válido.")

def atualizar(lista):
    try:
        id_busca = int(input("Digite o ID do filme: "))
        for filme in lista:
            if filme["id"] == id_busca:
                filme["nome"] = input("Novo nome: ").strip()
                filme["genero"] = input("Novo gênero: ").strip()
                filme["ano"] = input("Novo ano: ").strip()
                salvar(lista)
                print("Filme atualizado com sucesso!")
                return
        print("ID não encontrado.")
    except ValueError:
        print("Digite um número válido.")

def deletar(lista):
    try:
        id_busca = int(input("Digite o ID do filme: "))
        for filme in lista:
            if filme["id"] == id_busca:
                lista.remove(filme)
                salvar(lista)
                print("Filme removido com sucesso!")
                return
        print("ID não encontrado.")
    except ValueError:
        print("Digite um número válido.")

def menu():
    lista = carregar()
    while True:
        print("\n--- CATÁLOGO DE FILMES ---")
        print("1 - Listar filmes")
        print("2 - Criar filme")
        print("3 - Ler filme por ID")
        print("4 - Atualizar filme")
        print("5 - Deletar filme")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            listar(lista)
        elif opcao == "2":
            criar(lista)
        elif opcao == "3":
            ler(lista)
        elif opcao == "4":
            atualizar(lista)
        elif opcao == "5":
            deletar(lista)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

menu()
