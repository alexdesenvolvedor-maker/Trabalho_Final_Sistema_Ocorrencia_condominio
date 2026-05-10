import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from models.Morador import Morador


class TelaMoradores:

    def __init__(self):

        self.model = Morador()

        # ==========================================
        # JANELA
        # ==========================================

        self.janela = tk.Tk()

        self.janela.title("Cadastro de Moradores")

        self.janela.geometry("700x550")

        self.janela.resizable(False, False)

        # ==========================================
        # TITULO
        # ==========================================

        tk.Label(
            self.janela,
            text="CADASTRO DE MORADORES",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        # ==========================================
        # FRAME FORMULARIO
        # ==========================================

        frame_formulario = tk.Frame(
            self.janela
        )

        frame_formulario.pack(pady=10)

        # ==========================================
        # UNIDADE
        # ==========================================

        tk.Label(
            frame_formulario,
            text="Unidade"
        ).grid(row=0, column=0, pady=5)

        self.entry_unidade = tk.Entry(
            frame_formulario,
            width=35
        )

        self.entry_unidade.grid(
            row=1,
            column=0,
            pady=5
        )

        # ==========================================
        # NOME
        # ==========================================

        tk.Label(
            frame_formulario,
            text="Nome"
        ).grid(row=2, column=0, pady=5)

        self.entry_nome = tk.Entry(
            frame_formulario,
            width=35
        )

        self.entry_nome.grid(
            row=3,
            column=0,
            pady=5
        )

        # ==========================================
        # LOGIN
        # ==========================================

        tk.Label(
            frame_formulario,
            text="Login"
        ).grid(row=4, column=0, pady=5)

        self.entry_login = tk.Entry(
            frame_formulario,
            width=35
        )

        self.entry_login.grid(
            row=5,
            column=0,
            pady=5
        )

        # ==========================================
        # SENHA
        # ==========================================

        tk.Label(
            frame_formulario,
            text="Senha"
        ).grid(row=6, column=0, pady=5)

        self.entry_senha = tk.Entry(
            frame_formulario,
            width=35,
            show="*"
        )

        self.entry_senha.grid(
            row=7,
            column=0,
            pady=5
        )

        # ==========================================
        # FRAME BOTOES TOPO
        # ==========================================

        frame_botoes_topo = tk.Frame(
            self.janela
        )

        frame_botoes_topo.pack(pady=15)

        # ==========================================
        # BOTAO CADASTRAR
        # ==========================================

        tk.Button(
            frame_botoes_topo,
            text="Cadastrar",
            width=15,
            bg="lightblue",
            command=self.cadastrar
        ).grid(row=0, column=0, padx=10)

        # ==========================================
        # BOTAO VOLTAR
        # ==========================================

        tk.Button(
            frame_botoes_topo,
            text="Voltar",
            width=15,
            bg="lightgray",
            command=self.voltar
        ).grid(row=0, column=1, padx=10)

        # ==========================================
        # TABELA
        # ==========================================

        self.tree = ttk.Treeview(
            self.janela,
            columns=(
                "ID",
                "UNIDADE",
                "NOME"
            ),
            show="headings",
            height=12
        )

        self.tree.heading("ID", text="ID")
        self.tree.heading("UNIDADE", text="UNIDADE")
        self.tree.heading("NOME", text="NOME")

        self.tree.column("ID", width=50)
        self.tree.column("UNIDADE", width=150)
        self.tree.column("NOME", width=300)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # ==========================================
        # FRAME BOTOES INFERIORES
        # ==========================================

        frame_botoes_inferiores = tk.Frame(
            self.janela
        )

        frame_botoes_inferiores.pack(pady=10)

        # ==========================================
        # BOTAO EXCLUIR
        # ==========================================

        tk.Button(
            frame_botoes_inferiores,
            text="Excluir",
            width=15,
            bg="lightcoral",
            command=self.excluir
        ).grid(row=0, column=0, padx=10)

        # ==========================================
        # CARREGAR DADOS
        # ==========================================

        self.carregar()

        self.janela.mainloop()

    # ==============================================
    # CADASTRAR
    # ==============================================

    def cadastrar(self):

        unidade = self.entry_unidade.get()

        nome = self.entry_nome.get()

        login = self.entry_login.get()

        senha = self.entry_senha.get()

        # ==========================================
        # VALIDACAO
        # ==========================================

        if (
                unidade == "" or
                nome == "" or
                login == "" or
                senha == ""
        ):

            messagebox.showwarning(
                "Aviso",
                "Preencha todos os campos"
            )

            return

        # ==========================================
        # CADASTRAR
        # ==========================================

        self.model.cadastrar(
            unidade,
            nome,
            login,
            senha
        )

        messagebox.showinfo(
            "Sucesso",
            "Morador cadastrado com sucesso"
        )

        # ==========================================
        # LIMPAR CAMPOS
        # ==========================================

        self.entry_unidade.delete(0, tk.END)

        self.entry_nome.delete(0, tk.END)

        self.entry_login.delete(0, tk.END)

        self.entry_senha.delete(0, tk.END)

        self.carregar()

    # ==============================================
    # CARREGAR
    # ==============================================

    def carregar(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        moradores = self.model.listar()

        for morador in moradores:

            self.tree.insert(
                "",
                tk.END,
                values=morador
            )

    # ==============================================
    # EXCLUIR
    # ==============================================

    def excluir(self):

        item = self.tree.selection()

        if not item:

            messagebox.showwarning(
                "Aviso",
                "Selecione um morador"
            )

            return

        dados = self.tree.item(item)

        id_morador = dados['values'][0]

        self.model.excluir(id_morador)

        messagebox.showinfo(
            "Sucesso",
            "Morador excluído"
        )

        self.carregar()

    # ==============================================
    # VOLTAR
    # ==============================================

    def voltar(self):

        self.janela.destroy()

        from views.TelaMenu import TelaMenu

        TelaMenu()