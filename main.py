# ==========================================
# AGENDADOR DE TAREFAS
# Autor: Exemplo para iniciantes
# ==========================================

import os

# Array (Lista) que armazenará todas as tarefas
tarefas = []

def limpar_tela():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

# -------------------------
# Cadastro de tarefa
# -------------------------
def cadastrar_tarefa():
    limpar_tela()
    print("\n===== CADASTRAR TAREFA =====")

    descricao = input("Descrição: ")
    data = input("Data (dd/mm/aaaa): ")
    hora_inicio = input("Hora de início: ")
    hora_termino = input("Hora de término: ")

    tarefa = {
        "descricao": descricao,
        "data": data,
        "inicio": hora_inicio,
        "termino": hora_termino
    }

    tarefas.append(tarefa)

    print("\n✅ Tarefa criada com sucesso!")
    input("\nPressione ENTER para voltar ao menu...")

# -------------------------
# Listar tarefas
# -------------------------
def listar_tarefas():
    limpar_tela()
    print("\n===== LISTA DE TAREFAS =====")

    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        input("\nPressione ENTER para voltar ao menu...")
        return

    for i in range(len(tarefas)):
        print(f"\nTarefa {i + 1}")
        print(f"Descrição : {tarefas[i]['descricao']}")
        print(f"Data      : {tarefas[i]['data']}")
        print(f"Início    : {tarefas[i]['inicio']}")
        print(f"Término   : {tarefas[i]['termino']}")
        print("-" * 30)

    input("\nPressione ENTER para voltar ao menu...")

# -------------------------
# Remover tarefa
# -------------------------
def remover_tarefa():
    limpar_tela()
    print("\n===== REMOVER TAREFA =====")
    
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada para remover.")
        input("\nPressione ENTER para voltar ao menu...")
        return

    # Mostra as tarefas antes de perguntar qual remover
    for i in range(len(tarefas)):
        print(f"{i + 1} - {tarefas[i]['descricao']}")

    try:
        numero = int(input("\nDigite o número da tarefa para remover: "))
        if numero >= 1 and numero <= len(tarefas):
            tarefas.pop(numero - 1)
            print("\n✅ Tarefa removida com sucesso!")
        else:
            print("Número inválido!")
    except ValueError:
        print("Por favor, digite um número válido!")

    input("\nPressione ENTER para voltar ao menu...")

# -------------------------
# Pesquisar tarefa
# -------------------------
def pesquisar_tarefa():
    limpar_tela()
    print("\n===== PESQUISAR TAREFA =====")
    palavra = input("Digite a palavra para pesquisar: ")
    encontrou = False

    print("\n===== RESULTADO =====")
    for tarefa in tarefas:
        if palavra.lower() in tarefa["descricao"].lower():
            print("----------------------------")
            print("Descrição :", tarefa["descricao"])
            print("Data      :", tarefa["data"])
            print("Início    :", tarefa["inicio"])
            print("Término   :", tarefa["termino"])
            encontrou = True

    if not encontrou:
        print("Nenhuma tarefa encontrada.")
        
    input("\nPressione ENTER para voltar ao menu...")

# -------------------------
# Menu
# -------------------------
def menu():
    while True:
        limpar_tela()
        print("==============================")
        print("      AGENDADOR DE TAREFAS")
        print("==============================")
        print("1 - Cadastrar tarefa")
        print("2 - Listar tarefas")
        print("3 - Pesquisar tarefa")
        print("4 - Remover tarefa")
        print("5 - Sair")
        print("==============================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            pesquisar_tarefa()
        elif opcao == "4":
            remover_tarefa()
        elif opcao == "5":
            print("\nPrograma encerrado!")
            break
        else:
            print("\nOpção inválida!")
            input("\nPressione ENTER para tentar novamente...")

# Programa principal
if __name__ == "__main__":
    menu()