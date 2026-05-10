import sqlite3

class Database:

    def __init__(self):

        self.connection = sqlite3.connect(
            "condominio.db"
        )

        self.cursor = self.connection.cursor()

        self.criar_tabelas()

    def criar_tabelas(self):

        # ADMINISTRADORES

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios_admin(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            login TEXT UNIQUE,
            senha TEXT,
            cargo TEXT
        )
        """)

        # MORADORES

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS moradores(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            unidade TEXT,
            nome TEXT,
            login TEXT UNIQUE,
            senha TEXT
        )
        """)

        # OCORRENCIAS

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS ocorrencias(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            data_ocorrencia TEXT,

            descricao TEXT,

            status TEXT,

            nota INTEGER,

            id_morador INTEGER,

            FOREIGN KEY(id_morador)
            REFERENCES moradores(id)
        )
        """)

        self.connection.commit()

        self.criar_admin_padrao()

    def criar_admin_padrao(self):

        self.cursor.execute("""
        SELECT * FROM usuarios_admin
        WHERE login='admin'
        """)

        usuario = self.cursor.fetchone()

        if usuario is None:

            self.cursor.execute("""
            INSERT INTO usuarios_admin(
                nome,
                login,
                senha,
                cargo
            )
            VALUES(?,?,?,?)
            """,
            (
                "Administrador",
                "admin",
                "123",
                "Sindico"
            ))

            self.connection.commit()

    def executar(self, sql, parametros=()):

        self.cursor.execute(sql, parametros)

        self.connection.commit()

    def consultar(self, sql, parametros=()):

        self.cursor.execute(sql, parametros)

        return self.cursor.fetchall()