from model import FinanceModel
from view import FinanceView

class FinanceController:
    def __init__(self, model, view):
        self.model, self.view = model, view
        self.view.btn_add_carro.config(command=self.save_carro)
        self.view.btn_del_carro.config(command=self.excluir_carro)
        self.view.btn_add_marca.config(command=self.save_marca)
        self.view.btn_add_cliente.config(command=self.save_cliente)
        self.view.btn_add_vendedor.config(command=self.save_vendedor)
        self.view.btn_add_venda.config(command=self.save_venda)
        self.refresh_all()

    def save_carro(self):
        m, c, nome_marca = self.view.e_modelo.get(), self.view.e_cor.get(), self.view.cb_marcas.get()
        if m and nome_marca:
            marcas = self.model.get_marcas()
            id_marca = next((ma[0] for ma in marcas if ma[1].lower() == nome_marca.lower()), None)
            if id_marca is None:
                self.model.add_marca(nome_marca)
                id_marca = self.model.get_marcas()[-1][0]
            self.model.add_carro(m, c, id_marca)
            self.refresh_all()

    def excluir_carro(self):
        sel = self.view.tab_carros.selection()
        if sel:
            id_carro = self.view.tab_carros.item(sel)['values'][0]
            self.model.deletar("carros", id_carro)
            self.refresh_all()

    def save_marca(self):
        if self.view.e_nome_marca.get():
            self.model.add_marca(self.view.e_nome_marca.get())
            self.refresh_all()

    def save_cliente(self):
        if self.view.e_nome_cliente.get():
            self.model.add_cliente(self.view.e_nome_cliente.get(), self.view.e_cpf_cliente.get())
            self.refresh_all()

    def save_vendedor(self):
        if self.view.e_nome_vendedor.get():
            self.model.add_vendedor(self.view.e_nome_vendedor.get())
            self.refresh_all()

    def save_venda(self):
        try:
            c = self.view.cb_venda_carro.get().split(" - ")[0]
            cl = self.view.cb_venda_cliente.get().split(" - ")[0]
            v = self.view.cb_venda_vendedor.get().split(" - ")[0]
            self.model.add_venda(c, cl, v)
            self.refresh_all()
        except: pass

    def refresh_all(self):
        self.update_tab(self.view.tab_carros, self.model.get_carros())
        self.update_tab(self.view.tab_marcas, self.model.get_marcas())
        self.update_tab(self.view.tab_clientes, self.model.get_clientes())
        self.update_tab(self.view.tab_vendedores, self.model.get_vendedores())
        self.update_tab(self.view.tab_vendas, self.model.get_vendas())
        
        self.view.cb_marcas['values'] = [m[1] for m in self.model.get_marcas()]
        self.view.cb_venda_carro['values'] = [f"{c[0]} - {c[1]}" for c in self.model.get_carros()]
        self.view.cb_venda_cliente['values'] = [f"{cl[0]} - {cl[1]}" for cl in self.model.get_clientes()]
        self.view.cb_venda_vendedor['values'] = [f"{v[0]} - {v[1]}" for v in self.model.get_vendedores()]

    def update_tab(self, tabela, dados):
        for i in tabela.get_children(): tabela.delete(i)
        for linha in dados: tabela.insert("", "end", values=linha)

if __name__ == "__main__":
    app = FinanceController(FinanceModel(), FinanceView())
    app.view.mainloop()