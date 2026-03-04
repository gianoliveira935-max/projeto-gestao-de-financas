import sqlite3
from datetime import datetime

class FinanceModel:
    def __init__(self):
        self.db = 'concessionaria.db'
        # Criando as 5 tabelas com Chaves Estrangeiras (Relacionamentos)
        self.executar_query('''CREATE TABLE IF NOT EXISTS marcas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT)''')
        self.executar_query('''CREATE TABLE IF NOT EXISTS carros (id INTEGER PRIMARY KEY AUTOINCREMENT, modelo TEXT, cor TEXT, marca_id INTEGER, FOREIGN KEY(marca_id) REFERENCES marcas(id))''')
        self.executar_query('''CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, cpf TEXT)''')
        self.executar_query('''CREATE TABLE IF NOT EXISTS vendedores (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT)''')
        self.executar_query('''CREATE TABLE IF NOT EXISTS vendas (id INTEGER PRIMARY KEY AUTOINCREMENT, carro_id INTEGER, cliente_id INTEGER, vendedor_id INTEGER, data TEXT, FOREIGN KEY(carro_id) REFERENCES carros(id), FOREIGN KEY(cliente_id) REFERENCES clientes(id), FOREIGN KEY(vendedor_id) REFERENCES vendedores(id))''')

    def executar_query(self, sql, params=()):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()
        cursor.execute(sql, params)
        res = cursor.fetchall()
        conn.commit()
        conn.close()
        return res

    # Funções de Inserção
    def add_carro(self, m, c, id_m): self.executar_query("INSERT INTO carros (modelo, cor, marca_id) VALUES (?,?,?)", (m, c, id_m))
    def add_marca(self, n): self.executar_query("INSERT INTO marcas (nome) VALUES (?)", (n,))
    def add_cliente(self, n, c): self.executar_query("INSERT INTO clientes (nome, cpf) VALUES (?,?)", (n, c))
    def add_vendedor(self, n): self.executar_query("INSERT INTO vendedores (nome) VALUES (?)", (n,))
    def add_venda(self, id_ca, id_cl, id_v): 
        data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.executar_query("INSERT INTO vendas (carro_id, cliente_id, vendedor_id, data) VALUES (?,?,?,?)", (id_ca, id_cl, id_v, data))

    # Funções de Busca (Leitura)
    def get_carros(self): return self.executar_query("SELECT c.id, c.modelo, c.cor, m.nome FROM carros c LEFT JOIN marcas m ON c.marca_id = m.id")
    def get_marcas(self): return self.executar_query("SELECT * FROM marcas")
    def get_clientes(self): return self.executar_query("SELECT * FROM clientes")
    def get_vendedores(self): return self.executar_query("SELECT * FROM vendedores")
    def get_vendas(self): return self.executar_query("SELECT v.id, c.modelo, cl.nome, ven.nome, v.data FROM vendas v JOIN carros c ON v.carro_id = c.id JOIN clientes cl ON v.cliente_id = cl.id JOIN vendedores ven ON v.vendedor_id = ven.id")

    # Função de Deleção
    def deletar(self, tabela, id_registro):
        self.executar_query(f"DELETE FROM {tabela} WHERE id = ?", (id_registro,))