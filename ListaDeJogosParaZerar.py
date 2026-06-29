import json

# --- FUNÇÕES DE PERSISTÊNCIA ---

def carregar_dados():
    try:
        with open("portfolio.json", "r") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        # Se não existir ou estiver corrompido, começamos do zero
        return []


def salvar_dados(lista_para_salvar):
    try:
        with open("portfolio.json", "w") as arquivo:
            # indent=4 deixa o arquivo fácil de ler para humanos
            json.dump(lista_para_salvar, arquivo, indent=4)
    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")


# --- INÍCIO DO PROGRAMA ---

print("Bem vindo a Lista de jogos para zerar de Felipe Minusso!")

# Carregamos a "memória" assim que o programa abre
lista = carregar_dados()

while True:
    comando = input("\nDigite algum comando (ABOUT/QUIT/ADD/LIST/UPDATE/DELETE): ").upper()

    if comando == "ABOUT":
        print("Esta é uma lista de jogos para zerar! :)")

    elif comando == "QUIT":
        # SALVANDO antes de sair
        salvar_dados(lista)
        print("Saindo e salvando nossa lista... Até logo!")
        break

    elif comando == "ADD":
        # Robustez: usando try para evitar crash se o usuário não digitar número
        try:
            quantidade_input = input("Quantos jogos gostaria de acrescentar? ")
            quantidade_jogo = int(quantidade_input)

            if quantidade_jogo <= 0:
                print("ERRO: O valor deve ser maior que 0.")
                continue

            for i in range(quantidade_jogo):
                nome_jogo = input("Digite o nome do jogo: ")
                genero_jogo = input(f"Qual o gênero do jogo {nome_jogo}? ")
                informacoes_jogo = {
                    "nome": nome_jogo,
                    "historico": [],
                    "genero": genero_jogo
                }
                lista.append(informacoes_jogo)
            print("Jogos adicionados com sucesso!")

        except ValueError:
            print("ERRO: Formato inválido. Por favor, digite um número inteiro.")

    elif comando == 'LIST':
        if not lista:
            print('A lista está vazia.')
        else:
            for index, jogo in enumerate(lista, start=1):
                print(f"\n{index}º Jogo: {jogo['nome']} ({jogo['genero']})")
                if jogo['historico']:
                    print(f"   Histórico: {jogo['historico']}")

    elif comando == 'UPDATE':
        editar = input("Qual jogo deseja editar? ")
        achou = False
        for i in lista:
            if i["nome"] == editar:
                achou = True
                mudar = input("Mudar o que? (Nome/Gênero): ").upper()
                if mudar == "NOME":
                    novo = input("Novo nome: ")
                    i["historico"].append(("30/04/2026", "Nome alterado", novo))
                    i["nome"] = novo
                elif mudar in ["GÊNERO", "GENERO"]:
                    novo = input("Novo gênero: ")
                    i["historico"].append(("30/04/2026", "Gênero alterado", novo))
                    i["genero"] = novo
                print("Atualizado!")
                break
        if not achou: print("Jogo não encontrado.")

    elif comando == 'DELETE':
        deletar = input("Qual jogo deseja remover? ")
        for i in lista:
            if i["nome"] == deletar:
                lista.remove(i)
                print("Removido!")
                break
    else:
        print("ERRO: Comando não reconhecido.")