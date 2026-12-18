from tkinter import ttk
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.controller=None
        self.title("Sistema Agenda")
        self.geometry("900x600")
        self.minsize(800, 500)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.criar_menu_lateral()
        self.criar_area_principal()
        self.mostrar_tela("Dashboard")

    def criar_menu_lateral(self):
        self.menu=ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#0D47A1")
        self.menu.grid(row=0, column=0, sticky="ns")
        self.menu.pack_propagate(False)

        ctk.CTkLabel(
            self.menu, text="Sistema Agenda",
            font=("Arial", 18, "bold"), text_color="white"
        ).pack(pady=(25, 30))

        for nome in ["Dashboard", "Clientes", "Serviços", "Agendamentos"]:
            ctk.CTkButton(
                self.menu, text=nome, height=40, anchor="w",
                fg_color="transparent", hover_color="#1565C0",
                command=lambda n=nome: self.mostrar_tela(n)
            ).pack(fill="x", padx=10, pady=3)

    def criar_area_principal(self):
        self.principal=ctk.CTkFrame(self, fg_color="#F5F5F5", corner_radius=0)
        self.principal.grid(row=0, column=1, sticky="nsew")
        self.principal.grid_columnconfigure(0, weight=1)
        self.principal.grid_rowconfigure(1, weight=1)

        self.titulo=ctk.CTkLabel(
            self.principal, text="",
            font=("Arial", 24, "bold"), text_color="#1565C0"
            )
        self.titulo.grid(row=0, column=0, padx=20, pady=20, sticky="w")

        self.conteudo=ctk.CTkFrame(self.principal, fg_color="white")
        self.conteudo.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")

    def mostrar_tela(self, nome):
        self.titulo.configure(text=nome)
        for widget in self.conteudo.winfo_children():
            widget.destroy()

        if nome == "Dashboard":
            self.tela_dashboard()
        elif nome == "Clientes":
            self.tela_clientes()
        elif nome == "Serviços":
            self.tela_servicos()
        elif nome == "Agendamentos":
            self.tela_agendamentos()

    def criar_card(self, pai, titulo, valor, cor, coluna):
        card=ctk.CTkFrame(pai, fg_color=cor, corner_radius=10, height=100)
        card.grid(row=0, column=coluna, padx=10, pady=10, sticky="ew")
        ctk.CTkLabel(
            card, text=titulo,
            font=("Arial", 14), text_color="white"
        ).pack(pady=(15, 0))
        ctk.CTkLabel(
            card, text=valor,
            font=("Arial", 32, "bold"), text_color="white"
        ).pack(pady=(0, 15))

    def tela_dashboard(self):
        cards=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        cards.pack(fill="x", padx=10, pady=10)
        cards.grid_columnconfigure((0, 1, 2), weight=1, uniform="cards")

        self.criar_card(cards, "Clientes", "0", "#1565C0", 0)
        self.criar_card(cards, "Agendamentos hoje", "0", "#2E7D32", 1)
        self.criar_card(cards, "Horários livres", "10", "#6A1B9A", 2)

    def tela_clientes(self):
        form=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=(20, 10))

        ctk.CTkLabel(form, text="Nome:").grid(row=0, column=0, padx=5, sticky="w")
        self.entry_nome=ctk.CTkEntry(form, width=250)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(form, text="Telefone:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.entry_telefone=ctk.CTkEntry(form, width=180)
        self.entry_telefone.grid(row=0, column=3, padx=5, pady=5)

        #CRUD
        botoes=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        botoes.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(botoes, text="Cadastrar", fg_color="#2E7D32", hover_color="#1B5E20", width=100, command=lambda: self.controller.cadastrar_cliente()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Consultar", fg_color="#1565C0", hover_color="#0D47A1", width=100, command=lambda: self.controller.consultar_cliente()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Editar", fg_color="#EF6C00", hover_color="#E65100", width=100, command=lambda: self.controller.editar_cliente()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Excluir", fg_color="#C62828", hover_color="#B71C1C", width=100, command=lambda: self.controller.excluir_cliente()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Limpar", fg_color="#616161", hover_color="#424242", width=100, command=lambda: self.controller.limpar_cliente()).pack(side="left", padx=5)

        ctk.CTkLabel(
            self.conteudo, text="Clientes Cadastrados",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=25, pady=(10, 5))

        self.tabela=ttk.Treeview(
            self.conteudo, columns=("id", "nome", "telefone"),
            show="headings", height=10
        )
        self.tabela.heading("id", text="ID")
        self.tabela.heading("nome", text="Nome")
        self.tabela.heading("telefone", text="Telefone")
        self.tabela.column("id", width=50, anchor="center")
        self.tabela.column("nome", width=250)
        self.tabela.column("telefone", width=150)
        self.tabela.pack(fill="both", expand=True, padx=25, pady=(0, 20))
        self.tabela.bind("<<TreeviewSelect>>", self.controller.selecionar_cliente)
        self.controller.listar_clientes()

    def tela_servicos(self):
        form=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=(20, 10))

        ctk.CTkLabel(form, text="Serviço:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.entry_servico=ctk.CTkEntry(form, width=250)
        self.entry_servico.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(form, text="Valor (R$):").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.entry_valor=ctk.CTkEntry(form, width=120)
        self.entry_valor.grid(row=0, column=3, padx=5, pady=5)

        botoes=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        botoes.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(botoes, text="Cadastrar", fg_color="#2E7D32", hover_color="#1B5E20", width=100, command=lambda: self.controller.cadastrar_servico()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Consultar", fg_color="#1565C0", hover_color="#0D47A1", width=100, command=lambda: self.controller.consultar_servico()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Editar", fg_color="#EF6C00", hover_color="#E65100", width=100, command=lambda: self.controller.editar_servico()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Excluir", fg_color="#C62828", hover_color="#B71C1C", width=100, command=lambda: self.controller.excluir_servico()).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Limpar", fg_color="#616161", hover_color="#424242", width=100, command=lambda: self.controller.limpar_servico()).pack(side="left", padx=5)

        ctk.CTkLabel(
            self.conteudo, text="Serviços Cadastrados",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=25, pady=(10, 5))

        self.tabela=ttk.Treeview(
            self.conteudo, columns=("id", "servico", "valor"),
            show="headings", height=10
        )
        self.tabela.heading("id", text="ID")
        self.tabela.heading("servico", text="Serviço")
        self.tabela.heading("valor", text="Valor (R$)")
        self.tabela.column("id", width=50, anchor="center")
        self.tabela.column("servico", width=250)
        self.tabela.column("valor", width=150)
        self.tabela.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        self.tabela.bind("<<TreeviewSelect>>", self.controller.selecionar_servico)
        self.controller.listar_servicos()

    #tela agendamentos
    def tela_agendamentos(self):
        form=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=(20, 10))

        ctk.CTkLabel(form, text="Cliente:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.combo_cliente=ctk.CTkComboBox(form, values=["Selecione"], width=200)
        self.combo_cliente.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(form, text="Serviço:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.combo_servico=ctk.CTkComboBox(form, values=["Selecione"], width=200)
        self.combo_servico.grid(row=0, column=3, padx=5, pady=5)

        ctk.CTkLabel(form, text="Data:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.entry_data=ctk.CTkEntry(form, width=200, placeholder_text="dd/mm/aaaa")
        self.entry_data.grid(row=1, column=1, padx=5, pady=5)
        
        ctk.CTkLabel(form, text="Hora:").grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.combo_hora=ctk.CTkComboBox(
            form, width=200,
            values=["08:00", "09:00", "10:00", "11:00", "12:00",
                    "13:00", "14:00", "15:00", "16:00", "17:00"]
        )
        self.combo_hora.grid(row=1, column=3, padx=5, pady=5)
        self.combo_hora.set("08:00")

        botoes=ctk.CTkFrame(self.conteudo, fg_color="transparent")
        botoes.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(botoes, text="Cadastrar", fg_color="#2E7D32", hover_color="#1B5E20", width=100).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Consultar", fg_color="#1565C0", hover_color="#0D47A1", width=100).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Editar", fg_color="#EF6C00", hover_color="#E65100", width=100).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Excluir", fg_color="#C62828", hover_color="#B71C1C", width=100).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Limpar", fg_color="#616161", hover_color="#424242", width=100).pack(side="left", padx=5)        

        ctk.CTkLabel(
            self.conteudo, text="Agendamentos Cadastrados",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=25, pady=(10, 5))

        self.tabela=ttk.Treeview(
            self.conteudo, columns=("id", "cliente", "servico", "data", "hora"),
            show="headings", height=10
        )
        self.tabela.heading("id", text="ID")
        self.tabela.heading("cliente", text="Cliente")
        self.tabela.heading("servico", text="Serviço")
        self.tabela.heading("data", text="Data")
        self.tabela.heading("hora", text="Hora")
        self.tabela.column("id", width=50, anchor="center")
        self.tabela.column("cliente", width=150)
        self.tabela.column("servico", width=150)
        self.tabela.column("data", width=100, anchor="center")
        self.tabela.column("hora", width=80, anchor="center")
        self.tabela.pack(fill="both", expand=True, padx=25, pady=(0, 20))
