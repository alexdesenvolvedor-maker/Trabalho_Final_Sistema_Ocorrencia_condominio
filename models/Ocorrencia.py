from database.Database import Database
from datetime import datetime


class Ocorrencia:

    def __init__(self):

        self.db = Database()

    # ============================================
    # REGISTRAR
    # ============================================

    def registrar(self, descricao, id_morador):

        data = datetime.now().strftime(
            "%d/%m/%Y %H:%M"
        )

        sql = """
        INSERT INTO ocorrencias(

            data_ocorrencia,
            descricao,
            status,
            nota,
            id_morador

        )
        VALUES(?,?,?,?,?)
        """

        self.db.executar(
            sql,
            (
                data,
                descricao,
                "Pendente",
                None,
                id_morador
            )
        )

    # ============================================
    # LISTAR TODAS
    # ============================================

    def listar_todas(self):

        sql = """
        SELECT

            o.id,
            o.data_ocorrencia,
            o.descricao,
            o.status,
            o.nota,
            m.unidade,
            m.nome,
            m.id

        FROM ocorrencias o

        INNER JOIN moradores m
        ON o.id_morador = m.id

        ORDER BY o.id DESC
        """

        return self.db.consultar(sql)

    # ============================================
    # LISTAR POR MORADOR
    # ============================================

    def listar_por_morador(self, id_morador):

        sql = """
        SELECT

            o.id,
            o.data_ocorrencia,
            o.descricao,
            o.status,
            o.nota,
            m.unidade,
            m.nome,
            m.id

        FROM ocorrencias o

        INNER JOIN moradores m
        ON o.id_morador = m.id

        WHERE m.id=?

        ORDER BY o.id DESC
        """

        return self.db.consultar(
            sql,
            (id_morador,)
        )

    # ============================================
    # ALTERAR STATUS
    # ============================================

    def alterar_status(
            self,
            id_ocorrencia,
            status
    ):

        sql = """
        UPDATE ocorrencias

        SET status=?

        WHERE id=?
        """

        self.db.executar(
            sql,
            (
                status,
                id_ocorrencia
            )
        )

    # ============================================
    # DAR NOTA
    # ============================================

    def atribuir_nota(
            self,
            id_ocorrencia,
            nota
    ):

        sql = """
        UPDATE ocorrencias

        SET nota=?

        WHERE id=?
        """

        self.db.executar(
            sql,
            (
                nota,
                id_ocorrencia
            )
        )