import sqlite3

def criar_banco():
    conexao = sqlite3.connect("chamados.db")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS equipamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            setor TEXT NOT NULL,
            patrimonio TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            equipamento_id INTEGER NOT NULL,
            problema TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'aberto',
            data_abertura TEXT NOT NULL,
            FOREIGN KEY (equipamento_id) REFERENCES equipamentos (id)
        )
    """)

    conexao.commit()
    conexao.close()
    print("Banco de dados criado com sucesso!")

if __name__ == "__main__":
    criar_banco()