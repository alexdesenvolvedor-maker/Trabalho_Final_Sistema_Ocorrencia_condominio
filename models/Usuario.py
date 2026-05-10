from database.Database import Database

class Usuario:

    def __init__(self):

        self.db = Database()

    # LOGIN ADMINISTRATIVO

    def autenticar_admin(self, login, senha):

        sql = """
        SELECT *
        FROM usuarios_admin

        WHERE login=?
        AND senha=?
        """

        usuario = self.db.consultar(
            sql,
            (login, senha)
        )

        return usuario

    # LOGIN MORADOR

    def autenticar_morador(self, login, senha):

        sql = """
        SELECT *
        FROM moradores

        WHERE login=?
        AND senha=?
        """

        usuario = self.db.consultar(
            sql,
            (login, senha)
        )

        return usuario