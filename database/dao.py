from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_stazioni():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                # Query che legge tutte le stazioni dal DB
                query = """ SELECT * FROM stazione """
                cursor.execute(query)
                result = []
                for row in cursor:
                    stazione = Stazione(**row)
                    result.append(stazione)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()



    @staticmethod
    def read_all_tratte(anno,dizionario_stazioni):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                # Query che filtra le tratte fino all'anno passato dall'utente
                query = """ SELECT * 
                            FROM tratta
                            WHERE anno<=%s """
                cursor.execute(query,(anno,))
                result = []
                for row in cursor:
                    # Recupero gli oggetti Stazione già creati partendo dai rispettivi ID nella riga
                    stazione1 = dizionario_stazioni[row["id_stazione1"]]
                    stazione2 = dizionario_stazioni[row["id_stazione2"]]
                    # Creo l'oggetto Tratta collegando i due oggetti Stazione e i campi della riga
                    tratta = Tratta(row["id"], stazione1, stazione2, row["distanza"], row["tipo"], row["durata"], row["anno"])
                    result.append(tratta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

