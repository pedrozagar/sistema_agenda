import sqlite3

#banco de dados
class Banco:
    def __init__(self, arquivo="agenda.db"):
        self.conexao=sqlite3.connect(arquivo)
        self.criar_tabelas()

    def criar_tabelas(self):
        cursor=self.conexao.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT
            ) 
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS servicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                valor REAL NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_id INTEGER NOT NULL,
                servico_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                hora TEXT NOT NULL,
                FOREIGN KEY (cliente_id) REFERENCES clientes(id),
                FOREIGN KEY (servico_id) REFERENCES servicos(id)
            )        
        """)
        self.conexao.commit()

#CRUD - CREATE, READ, UPDATE & DELETE 
    def inserir_cliente(self, nome, telefone):
        self.conexao.execute(
            "INSERT INTO clientes (nome, telefone) VALUES (?, ?)",
            (nome, telefone)
         )
        self.conexao.commit()

    def listar_clientes(self, busca=""):
        cursor=self.conexao.execute(
            "SELECT id, nome, telefone FROM clientes WHERE nome LIKE ? ORDER BY nome",
            (f"%{busca}%",)
        )
        return cursor.fetchall()
    
    def atualizar_cliente(self, id_cliente, nome, telefone):
        self.conexao.execute("UPDATE clientes SET nome = ?, telefone = ? WHERE id = ?",
            (nome, telefone, id_cliente)
        )
        self.conexao.commit()

    def excluir_cliente(self, id_cliente):
        self.conexao.execute("DELETE FROM clientes WHERE id = ?", (id_cliente,))
        self.conexao.commit()

#CRUD - CREATE, READ, UPDATE & DELETE
    def inserir_servico(self, nome, valor):
        self.conexao.execute(
            "INSERT INTO servicos (nome, valor) VALUES (?, ?)",
            (nome, valor)
        )
        self.conexao.commit()

    def listar_servicos(self, busca=""):
        cursor=self.conexao.execute(
            "SELECT id, nome, valor FROM servicos WHERE nome LIKE ? ORDER BY nome",
            (f"%{busca}%",)
        )
        return cursor.fetchall()
    
    def atualizar_servico(self, id_servico, nome, valor):
        self.conexao.execute(
            "UPDATE servicos SET nome = ?, valor = ? WHERE id = ?",
            (nome, valor, id_servico)
        )
        self.conexao.commit()

    def excluir_servico(self, id_servico):
        self.conexao.execute(
            "DELETE FROM servicos WHERE id = ?",
            (id_servico,)
        )
        self.conexao.commit()
        