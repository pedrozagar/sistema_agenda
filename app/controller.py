from tkinter import messagebox

class Controller:
    def __init__(self, view, banco):
        self.view=view
        self.banco=banco
        self.view.controller=self

    def listar_clientes(self, busca=""):
        for item in self.view.tabela.get_children():
            self.view.tabela.delete(item)
        for cliente in self.banco.listar_clientes(busca):
            self.view.tabela.insert("", "end", values=cliente)

    def cadastrar_cliente(self):
        nome=self.view.entry_nome.get().strip()
        telefone=self.view.entry_telefone.get().strip()

        if not nome:
            messagebox.showerror("Erro", "Informe o nome do cliente.")
            return
        
        self.banco.inserir_cliente(nome, telefone)
        messagebox.showinfo("Sucesso", "Cliente cadastrado!")
        self.limpar_cliente()

    def consultar_cliente(self):
        busca=self.view.entry_nome.get().strip()
        self.listar_clientes(busca)

    def limpar_cliente(self):
        self.view.entry_nome.delete(0, "end")
        self.view.entry_telefone.delete(0, "end")
        self.listar_clientes()

    def selecionar_cliente(self, event=None):
        selecionado=self.view.tabela.selection()
        
        if not selecionado:
            return
        
        valores=self.view.tabela.item(selecionado[0], "values")
        self.view.entry_nome.delete(0, "end")
        self.view.entry_nome.insert(0, valores[1])
        self.view.entry_telefone.delete(0, "end")
        self.view.entry_telefone.insert(0, valores[2])

    def editar_cliente(self):
        selecionado=self.view.tabela.selection()
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um cliente na tabela.")
            return
        
        nome=self.view.entry_nome.get().strip()
        telefone=self.view.entry_telefone.get().strip()

        if not nome:
            messagebox.showerror("Erro", "Informe o nome do cliente.")
            return
        
        id_cliente=self.view.tabela.item(selecionado[0], "values")[0]
        self.banco.atualizar_cliente(id_cliente, nome, telefone)
        messagebox.showinfo("Sucesso", "Cliente atualizado!")
        self.limpar_cliente()

    def excluir_cliente(self):
        selecionado=self.view.tabela.selection()
        
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um cliente na tabela.")
            return
        
        if not messagebox.askyesno("Confirmar", "Deseja excluir este cliente?"):
            return
        
        id_cliente=self.view.tabela.item(selecionado[0], "values")[0]
        self.banco.excluir_cliente(id_cliente)
        messagebox.showinfo("Sucesso", "Cliente excluído!")
        self.limpar_cliente()

    #SERVIÇOS - FUNCIONALIDADES
    def ler_valor(self):
        texto=self.view.entry_valor.get().strip().replace(",", ".")
        try:
            valor=float(texto)
        except ValueError:
            return None
        return valor if valor >= 0 else None
    
    def listar_servicos(self, busca=""):
        for item in self.view.tabela.get_children():
            self.view.tabela.delete(item)
        for id_s, nome, valor in self.banco.listar_servicos(busca):
            self.view.tabela.insert("", "end", values=(id_s, nome, f"{valor:.2f}"))

    def cadastrar_servico(self):
        nome=self.view.entry_servico.get().strip()
        if not nome:
            messagebox.showerror("Erro", "Informe o nome do serviço.")
            return
        valor=self.ler_valor()
        if valor is None:
            messagebox.showerror("Erro", "Informe um valor válido (ex.: 50,00).")
            return
        
        self.banco.inserir_servico(nome, valor)
        messagebox.showinfo("Sucesso", "Serviço cadastrado!")
        self.limpar_servico()

    def consultar_servico(self):
        busca=self.view.entry_servico.get().strip()
        self.listar_servicos(busca)

    def limpar_servico(self):
        self.view.entry_servico.delete(0, "end")
        self.view.entry_valor.delete(0, "end")
        self.listar_servicos()

    def selecionar_servico(self, event=None):
        selecionado=self.view.tabela.selection()
        if not selecionado:
            return
        valores=self.view.tabela.item(selecionado[0], "values")
        self.view.entry_servico.delete(0, "end")
        self.view.entry_servico.insert(0, valores[1])
        self.view.entry_valor.delete(0, "end")
        self.view.entry_valor.insert(0, valores[2])

    def editar_servico(self):
        selecionado=self.view.tabela.selection()
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um serviço na tabela.")
            return
        
        nome=self.view.entry_servico.get().strip()
        if not nome:
            messagebox.showerror("Erro", "Informe o nome do serviço.")
            return
        valor=self.ler_valor()
        if valor is None:
            messagebox.showerror("Erro", "Informe um valor válido (ex.: 50,00).")
            return
        
        id_servico=self.view.tabela.item(selecionado[0], "values")[0]
        self.banco.atualizar_servico(id_servico, nome, valor)
        messagebox.showinfo("Sucesso", "Serviço atualizado!")
        self.limpar_servico()

    def excluir_servico(self):
        selecionado=self.view.tabela.selection()
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um serviço na tabela.")
            return
        
        if not messagebox.askyesno("Confirmar", "Deseja excluir este serviço?"):
            return
        
        id_servico=self.view.tabela.item(selecionado[0], "values")[0]
        self.banco.excluir_servico(id_servico)
        messagebox.showinfo("Sucesso", "Serviço excluído!")
        self.limpar_servico()

