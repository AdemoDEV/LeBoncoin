import mysql.connector
from mysql.connector import Error
from env.config_env import config
from log.log import ERROR, SUCCES

CONFIG = {
    'host': config("HOST"),
    'user': config("USER"),
    'password': config("PASSWORD"),
    'database': config("DATABASE"),
    'port': config("PORT")
}

class MySQL():
    #Crée une instance, Pour la connexion de DB (Pour utiliser partout sans a chaque fois demander une connexions)
    _instance = None
    #Si l'instance existe déja je la réutilise Sinon je la crée
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MySQL, cls).__new__(cls)
            try:
                cls._instance.database = mysql.connector.connect(
                    host=CONFIG['host'],
                    user=CONFIG['user'],
                    port=CONFIG["port"],
                    passwd=CONFIG["password"],
                    database=CONFIG['database']
                )
                SUCCES("MySQL", f"Connexion DB réussie {CONFIG['database']}.")
            except Error as err:
                ERROR("MySQL", f"ERREUR : {err}")
                cls._instance.database = None
            return cls._instance
                        
    def QueryExecute(self, sql, data):
        if not self.database:
            return
        DATABASE = self.database.cursor()
        try:
            DATABASE.execute(sql, data)
            self.database.commit()
        except Error as err:
            ERROR("MySQL", f"ERREUR : {err}")
        finally:
            DATABASE.close()
            
    def QueryFetch(self, sql, data):
        if not self.database:
            return
        DATABASE = self.database.cursor()
        try:
            DATABASE.execute(sql, data)
            result = DATABASE.fetchall()
            return result
        except Error as err:
            ERROR("MySQL", f"ERREUR : {err}")
        finally:
            DATABASE.close()