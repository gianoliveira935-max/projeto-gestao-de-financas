import tkinter as tk
from tkinter import ttk

class FinanceView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Concessionária MVC - Completo")
        self.geometry("900x650")

        self.abas = ttk.Notebook(self)
        self.aba1, self.aba2, self.aba3, self.aba4, self.aba5 = ttk.Frame(self.abas), ttk.Frame(self.abas), ttk.Frame(self.abas), ttk.Frame(self.abas), ttk.Frame(self.abas)

        self.abas.add(self.aba1, text="Carros")
        self.abas.add(self.aba2, text="Marcas")
        self.abas.add(self.aba3, text="Clientes")
        self.abas.add(self.aba4, text="Vendedores")
        self.abas.add(self.aba5, text="Vendas")
        self.abas.pack(expand=1, fill="both")

        self.montar_interfaces()

    def montar_interfaces(self):
        # ABA 1: CARROS
        tk.Label(self.aba1, text="Modelo:").grid(row=0, column=0); self.e_modelo = tk.Entry(self.aba1); self.e_modelo.grid(row=0, column=1)
        tk.Label(self.aba1, text="Cor:").grid(row=1, column=0); self.e_cor = tk.Entry(self.aba1); self.e_cor.grid(row=1, column=1)
        tk.Label(self.aba1, text="Marca:").grid(row=2, column=0); self.cb_marcas = ttk.Combobox(self.aba1, state="normal"); self.cb_marcas.grid(row=2, column=1)
        self.btn_add_carro = tk.Button(self.aba1, text="Salvar Carro", bg="blue", fg="white"); self.btn_add_carro.grid(row=3, column=0, pady=5)
        self.btn_del_carro = tk.Button(self.aba1, text="Excluir Selecionado", bg="red", fg="white"); self.btn_del_carro.grid(row=3, column=1, pady=5)
        self.tab_carros = self.criar_tabela(self.aba1, ("ID", "Modelo", "Cor", "Marca"), 4)

        # ABA 2: MARCAS
        tk.Label(self.aba2, text="Nome Marca:").grid(row=0, column=0); self.e_nome_marca = tk.Entry(self.aba2); self.e_nome_marca.grid(row=0, column=1)
        self.btn_add_marca = tk.Button(self.aba2, text="Salvar Marca", bg="green", fg="white"); self.btn_add_marca.grid(row=1, column=0, columnspan=2, pady=5)
        self.tab_marcas = self.criar_tabela(self.aba2, ("ID", "Nome"), 2)

        # ABA 3: CLIENTES
        tk.Label(self.aba3, text="Nome:").grid(row=0, column=0); self.e_nome_cliente = tk.Entry(self.aba3); self.e_nome_cliente.grid(row=0, column=1)
        tk.Label(self.aba3, text="CPF:").grid(row=1, column=0); self.e_cpf_cliente = tk.Entry(self.aba3); self.e_cpf_cliente.grid(row=1, column=1)
        self.btn_add_cliente = tk.Button(self.aba3, text="Salvar Cliente", bg="orange"); self.btn_add_cliente.grid(row=2, column=0, columnspan=2, pady=5)
        self.tab_clientes = self.criar_tabela(self.aba3, ("ID", "Nome", "CPF"), 3)

        # ABA 4: VENDEDORES
        tk.Label(self.aba4, text="Nome:").grid(row=0, column=0); self.e_nome_vendedor = tk.Entry(self.aba4); self.e_nome_vendedor.grid(row=0, column=1)
        self.btn_add_vendedor = tk.Button(self.aba4, text="Salvar Vendedor"); self.btn_add_vendedor.grid(row=1, column=0, columnspan=2, pady=5)
        self.tab_vendedores = self.criar_tabela(self.aba4, ("ID", "Nome"), 2)

        # ABA 5: VENDAS
        tk.Label(self.aba5, text="Carro:").grid(row=0, column=0); self.cb_venda_carro = ttk.Combobox(self.aba5, state="readonly"); self.cb_venda_carro.grid(row=0, column=1)
        tk.Label(self.aba5, text="Cliente:").grid(row=1, column=0); self.cb_venda_cliente = ttk.Combobox(self.aba5, state="readonly"); self.cb_venda_cliente.grid(row=1, column=1)
        tk.Label(self.aba5, text="Vendedor:").grid(row=2, column=0); self.cb_venda_vendedor = ttk.Combobox(self.aba5, state="readonly"); self.cb_venda_vendedor.grid(row=2, column=1)
        self.btn_add_venda = tk.Button(self.aba5, text="Finalizar Venda", bg="red", fg="white"); self.btn_add_venda.grid(row=3, column=0, columnspan=2, pady=5)
        self.tab_vendas = self.criar_tabela(self.aba5, ("ID", "Carro", "Cliente", "Vendedor", "Data"), 4)

    def criar_tabela(self, aba, colunas, row):
        tabela = ttk.Treeview(aba, columns=colunas, show="headings")
        for col in colunas: tabela.heading(col, text=col); tabela.column(col, width=150, anchor="center")
        tabela.grid(row=row, column=0, columnspan=2, padx=20, pady=20)
        return tabela