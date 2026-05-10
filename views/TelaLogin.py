import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from models.Usuario import Usuario


class TelaLogin:

    def __init__(self):

        self.usuario_model = Usuario()

        # ==========================================
        # JANELA
        # ==========================================

        self.janela = tk.Tk()

        self.janela.title("Login")

        self.janela.geometry("350x300")

        self.janela.resizable(False, False)

        # ==========================================
        # TITULO
        # ==========================================

        tk.Label(
            self.janela,
            text="SISTEMA DE OCORRÊNCIAS",
            font=("Arial", 14, "bold")
        ).pack(pady=15)

        # ==========================================
        # TIPO USUARIO
        # ==========================================

        tk.Label(
            self.janela,
            text="Tipo de Usuário"
        ).pack()

        self.combo_tipo = ttk.Combobox(
            self.janela,
            values=[
                "Administrador",
                "Morador"
            ],
            state="readonly"
        )

        self.combo_tipo.current(0)

        self.combo_tipo.pack(pady=5)

        # ==========================================
        # LOGIN
        # ==========================================

        tk.Label(
            self.janela,
            text="Login"
        ).pack()

        self.entry_login = tk.Entry(
            self.janela,
            width=30
        )

        self.entry_login.pack(pady=5)

        # ==========================================
        # SENHA
        # ==========================================

        tk.Label(
            self.janela,
            text="Senha"
        ).pack()

        self.entry_senha = tk.Entry(
            self.janela,
            show="*",
            width=30
        )

        self.entry_senha.pack(pady=5)

        # ==========================================
        # BOTAO LOGIN
        # ==========================================

        tk.Button(
            self.janela,
            text="Entrar",
            width=20,
            bg="lightblue",
            command=self.validar_login
        ).pack(pady=20)

    # ==============================================
    # VALIDAR LOGIN
    # ==============================================

    def validar_login(self):

        tipo = self.combo_tipo.get()

        login = self.entry_login.get()

        senha = self.entry_senha.get()

        # ==========================================
        # LOGIN ADMIN
        # ==========================================

        if tipo == "Administrador":

            usuario = self.usuario_model.autenticar_admin(
                login,
                senha
            )

            if usuario:

                self.janela.destroy()

                from views.TelaMenu import TelaMenu

                TelaMenu()

            else:

                messagebox.showerror(
                    "Erro",
                    "Login inválido"
                )

        # ==========================================
        # LOGIN MORADOR
        # ==========================================

        elif tipo == "Morador":

            usuario = self.usuario_model.autenticar_morador(
                login,
                senha
            )

            if usuario:

                self.janela.destroy()

                id_morador = usuario[0][0]

                from views.TelaOcorrencias import TelaOcorrencias

                TelaOcorrencias(
                    modo_morador=True,
                    id_morador=id_morador
                )

            else:

                messagebox.showerror(
                    "Erro",
                    "Login inválido"
                )

    # ==============================================
    # EXECUTAR
    # ==============================================

    def executar(self):

        self.janela.mainloop()