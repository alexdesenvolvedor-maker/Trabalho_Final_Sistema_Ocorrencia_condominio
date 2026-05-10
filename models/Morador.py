from database.Database import Database

class Morador:

    def __init__(self):

        self.db = Database()

    def cadastrar(
            self,
            unidade,
            nome,
            login,
            senha
    ):

        sql = """
        INSERT INTO moradores(
            unidade,
            nome,
            login,
            senha
        )
        VALUES(?,?,?,?)
        """

        self.db.executar(
            sql,
            (
                unidade,
                nome,
                login,
                senha
            )
        )

    def listar(self):

        sql = """
        SELECT id, unidade, nome
        FROM moradores
        """

        return self.db.consultar(sql)

    def excluir(self, id_morador):

        sql = """
        DELETE FROM moradores
        WHERE id=?
        """

        self.db.executar(sql, (id_morador,))