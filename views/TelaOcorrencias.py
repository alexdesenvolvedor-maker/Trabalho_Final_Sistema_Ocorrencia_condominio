import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from models.Ocorrencia import Ocorrencia


class TelaOcorrencias:

    def __init__(
            self,
            modo_morador=False,
            id_morador=None
    ):

        self.ocorrencia_model = Ocorrencia()

        self.modo_morador = modo_morador

        self.id_morador = id_morador

        self.janela = tk.Tk()

        self.janela.title("Ocorrências")

        self.janela.geometry("1100x650")

        self.janela.resizable(False, False)

        # ==========================================
        # TITULO
        # ==========================================

        if self.modo_morador:

            titulo = "MINHAS OCORRÊNCIAS"

        else:

            titulo = "PAINEL ADMINISTRATIVO"

        tk.Label(
            self.janela,
            text=titulo,
            font=("Arial", 15, "bold")
        ).pack(pady=10)

        # ==========================================
        # AREA MORADOR
        # ==========================================

        if self.modo_morador:

            tk.Label(
                self.janela,
                text="Descrição da Ocorrência"
            ).pack()

            self.entry_descricao = tk.Entry(
                self.janela,
                width=70
            )

            self.entry_descricao.pack(pady=5)

            tk.Button(
                self.janela,
                text="Registrar Ocorrência",
                width=25,
                bg="lightblue",
                command=self.registrar
            ).pack(pady=10)

        # ==========================================
        # TABELA
        # ==========================================

        colunas = (
            "ID",
            "DATA",
            "DESCRICAO",
            "STATUS",
            "NOTA",
            "UNIDADE",
            "MORADOR"
        )

        self.tree = ttk.Treeview(
            self.janela,
            columns=colunas,
            show="headings",
            height=18
        )

        for coluna in colunas:

            self.tree.heading(
                coluna,
                text=coluna
            )

        self.tree.column("ID", width=50)
        self.tree.column("DATA", width=150)
        self.tree.column("DESCRICAO", width=350)
        self.tree.column("STATUS", width=100)
        self.tree.column("NOTA", width=80)
        self.tree.column("UNIDADE", width=100)
        self.tree.column("MORADOR", width=180)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # ==========================================
        # FRAME BOTOES
        # ==========================================

        frame_botoes = tk.Frame(
            self.janela
        )

        frame_botoes.pack(pady=15)

        # ==========================================
        # ADMINISTRADOR
        # ==========================================

        if not self.modo_morador:

            tk.Button(
                frame_botoes,
                text="Marcar Resolvida",
                width=20,
                bg="lightgreen",
                command=self.resolver
            ).grid(row=0, column=0, padx=10)

        # ==========================================
        # MORADOR
        # ==========================================

        if self.modo_morador:

            tk.Button(
                frame_botoes,
                text="Dar Nota",
                width=20,
                bg="lightyellow",
                command=self.dar_nota
            ).grid(row=0, column=1, padx=10)

        # ==========================================
        # BOTAO VOLTAR
        # ==========================================

        tk.Button(
            frame_botoes,
            text="Voltar",
            width=20,
            bg="lightgray",
            command=self.voltar
        ).grid(row=0, column=2, padx=10)

        # ==========================================
        # CARREGAR DADOS
        # ==========================================

        self.carregar()

        self.janela.mainloop()

    # ==============================================
    # REGISTRAR OCORRENCIA
    # ==============================================

    def registrar(self):

        descricao = self.entry_descricao.get()

        if descricao == "":

            messagebox.showwarning(
                "Aviso",
                "Digite a descrição"
            )

            return

        self.ocorrencia_model.registrar(
            descricao,
            self.id_morador
        )

        messagebox.showinfo(
            "Sucesso",
            "Ocorrência registrada"
        )

        self.entry_descricao.delete(0, tk.END)

        self.carregar()

    # ==============================================
    # CARREGAR TABELA
    # ==============================================

    def carregar(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        # ==========================================
        # ADMINISTRADOR
        # ==========================================

        if not self.modo_morador:

            ocorrencias = (
                self.ocorrencia_model.listar_todas()
            )

        # ==========================================
        # MORADOR
        # ==========================================

        else:

            ocorrencias = (
                self.ocorrencia_model.listar_por_morador(
                    self.id_morador
                )
            )

        for ocorrencia in ocorrencias:

            self.tree.insert(
                "",
                tk.END,
                values=ocorrencia[:7]
            )

    # ==============================================
    # RESOLVER
    # ==============================================

    def resolver(self):

        item = self.tree.selection()

        if not item:

            messagebox.showwarning(
                "Aviso",
                "Selecione uma ocorrência"
            )

            return

        dados = self.tree.item(item)

        id_ocorrencia = dados['values'][0]

        self.ocorrencia_model.alterar_status(
            id_ocorrencia,
            "Resolvido"
        )

        messagebox.showinfo(
            "Sucesso",
            "Ocorrência resolvida"
        )

        self.carregar()

    # ==============================================
    # DAR NOTA
    # ==============================================

    def dar_nota(self):

        item = self.tree.selection()

        if not item:

            messagebox.showwarning(
                "Aviso",
                "Selecione uma ocorrência"
            )

            return

        dados = self.tree.item(item)

        status = dados['values'][3]

        if status != "Resolvido":

            messagebox.showwarning(
                "Aviso",
                "Ocorrência ainda pendente"
            )

            return

        id_ocorrencia = dados['values'][0]

        # ==========================================
        # JANELA NOTA
        # ==========================================

        janela_nota = tk.Toplevel()

        janela_nota.title("Avaliação")

        janela_nota.geometry("250x180")

        janela_nota.resizable(False, False)

        tk.Label(
            janela_nota,
            text="Nota de 0 a 10"
        ).pack(pady=10)

        entry_nota = tk.Entry(
            janela_nota
        )

        entry_nota.pack(pady=5)

        def salvar():

            try:

                nota = int(entry_nota.get())

                if nota < 0 or nota > 10:

                    messagebox.showwarning(
                        "Aviso",
                        "Nota inválida"
                    )

                    return

                self.ocorrencia_model.atribuir_nota(
                    id_ocorrencia,
                    nota
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Nota registrada"
                )

                janela_nota.destroy()

                self.carregar()

            except:

                messagebox.showerror(
                    "Erro",
                    "Digite um número válido"
                )

        tk.Button(
            janela_nota,
            text="Salvar Nota",
            command=salvar
        ).pack(pady=15)

    # ==============================================
    # VOLTAR
    # ==============================================

    def voltar(self):

        self.janela.destroy()

        if not self.modo_morador:

            from views.TelaMenu import TelaMenu

            TelaMenu()

        else:

            from views.TelaLogin import TelaLogin

            TelaLogin().executar()