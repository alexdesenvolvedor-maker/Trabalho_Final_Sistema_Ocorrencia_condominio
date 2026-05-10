import tkinter as tk


class TelaMenu:

    def __init__(self):

        # ==========================================
        # JANELA
        # ==========================================

        self.janela = tk.Tk()

        self.janela.title("Menu Principal")

        self.janela.geometry("350x300")

        self.janela.resizable(False, False)

        # ==========================================
        # TITULO
        # ==========================================

        tk.Label(
            self.janela,
            text="PAINEL ADMINISTRATIVO",
            font=("Arial", 15, "bold")
        ).pack(pady=20)

        # ==========================================
        # BOTAO MORADORES
        # ==========================================

        tk.Button(
            self.janela,
            text="Cadastrar Moradores",
            width=25,
            height=2,
            command=self.abrir_moradores
        ).pack(pady=10)

        # ==========================================
        # BOTAO OCORRENCIAS
        # ==========================================

        tk.Button(
            self.janela,
            text="Visualizar Ocorrências",
            width=25,
            height=2,
            command=self.abrir_ocorrencias
        ).pack(pady=10)

        # ==========================================
        # BOTAO SAIR
        # ==========================================

        tk.Button(
            self.janela,
            text="Sair",
            width=20,
            bg="lightcoral",
            command=self.sair
        ).pack(pady=20)

        self.janela.mainloop()

    # ==============================================
    # ABRIR MORADORES
    # ==============================================

    def abrir_moradores(self):

        self.janela.destroy()

        from views.TelaMoradores import TelaMoradores

        TelaMoradores()

    # ==============================================
    # ABRIR OCORRENCIAS
    # ==============================================

    def abrir_ocorrencias(self):

        self.janela.destroy()

        from views.TelaOcorrencias import TelaOcorrencias

        TelaOcorrencias()

    # ==============================================
    # SAIR
    # ==============================================

    def sair(self):

        self.janela.destroy()

        from views.TelaLogin import TelaLogin

        TelaLogin().executar()