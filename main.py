import sqlite3
from datetime import datetime

def conectar():
    return sqlite3.connect("chamados.db")

def cadastrar_equipamento():
    nome = input("Nome do equipamento: ")
    setor = input("Setor: ")
    patrimonio = input("Número de patrimônio: ")

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO equipamentos (nome, setor, patrimonio) VALUES (?, ?, ?)",
        (nome, setor, patrimonio)
    )
    conexao.commit()
    conexao.close()
    print("Equipamento cadastrado!\n")

def listar_equipamentos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, setor, patrimonio FROM equipamentos")
    equipamentos = cursor.fetchall()
    conexao.close()

    print("\n--- Equipamentos ---")
    for eq in equipamentos:
        print(f"ID {eq[0]} | {eq[1]} | Setor: {eq[2]} | Patrimônio: {eq[3]}")
    print()

def abrir_chamado():
    listar_equipamentos()
    equipamento_id = input("ID do equipamento com problema: ")
    problema = input("Descreva o problema: ")
    data = datetime.now().strftime("%d/%m/%Y %H:%M")

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO chamados (equipamento_id, problema, status, data_abertura) VALUES (?, ?, 'aberto', ?)",
        (equipamento_id, problema, data)
    )
    conexao.commit()
    conexao.close()
    print("Chamado aberto!\n")

def listar_chamados():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT chamados.id, equipamentos.nome, chamados.problema, chamados.status, chamados.data_abertura
        FROM chamados
        JOIN equipamentos ON chamados.equipamento_id = equipamentos.id
    """)
    chamados = cursor.fetchall()
    conexao.close()

    print("\n--- Chamados ---")
    for c in chamados:
        print(f"ID {c[0]} | {c[1]} | Problema: {c[2]} | Status: {c[3]} | Aberto em: {c[4]}")
    print()

def atualizar_status():
    listar_chamados()
    chamado_id = input("ID do chamado que deseja atualizar: ")
    novo_status = input("Novo status (aberto / em andamento / resolvido): ")

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "UPDATE chamados SET status = ? WHERE id = ?",
        (novo_status, chamado_id)
    )
    conexao.commit()
    conexao.close()
    print("Status atualizado!\n")

def menu():
    while True:
        print("=== Sistema de Chamados de TI ===")
        print("1 - Cadastrar equipamento")
        print("2 - Listar equipamentos")
        print("3 - Abrir chamado")
        print("4 - Listar chamados")
        print("5 - Atualizar status de chamado")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_equipamento()
        elif opcao == "2":
            listar_equipamentos()
        elif opcao == "3":
            abrir_chamado()
        elif opcao == "4":
            listar_chamados()
        elif opcao == "5":
            atualizar_status()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.\n")

if __name__ == "__main__":
    menu()