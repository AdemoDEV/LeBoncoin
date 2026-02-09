import mysql.connector
from mysql.connector import Error
from env.config_env import config

CONFIG = {
    'host': config("HOST"),
    'user': config("USER"),
    'password': config("PASSWORD"),
    'database': config("DATABASE"),
    'port': config("PORT")
}

class MySQL():
    def __init__(self):
        try:
            self.database = mysql.connector.connect(
                host     = CONFIG['host'],
                user     = CONFIG['user'],
                port     = CONFIG["port"],
                passwd   = CONFIG["password"],
                database = CONFIG['database']
            )
            
            self.AllowedTable = {}
            
            print(f"[MYSQL] CONNECTER SUCCES : {CONFIG['database']}")
        except Error as err:
            print(f"[MYSQL] ERREUR : {err}")
            
    def ConstructData(self, colonne):
        len_colonne = len(colonne)
        data = []
        for i in range(len_colonne):
            data.append("%s")
        return ",".join(data)
    
    def ConstructColonne(self, colonne):
        colonne_data = []
        for i in colonne["colonne"]:
            colonne_data.append(i)
        return ",".join(colonne_data)
    
    def ConstructCondition(self, requete):
        len_condition = len(requete["condition"])
        condition = []
        if len_condition > 1:
            for i in requete["condition"]:
                condition.append(i)
            return " AND ".join(condition)
        else:
            return requete["condition"][0]
        
        
    # INSERT = {
    #     "table": "test", #nom de la table
    #     "colonne": ["fist", "name"], #nom des colonne
    #     "data": [] # si c'est pour inserer plusieur fois une 
    # }
        
    def Insert(self, requete):
        connect = self.database
        if not connect:
            return
        db = connect.cursor()
        try:
            VALUES_SQL_DATA = self.ConstructData(requete["colonne"])
            VALUES_SQL_COLONNE = self.ConstructColonne(requete)
            db.execute(f"INSERT INTO {requete['table']} ({VALUES_SQL_COLONNE}) VALUES ({VALUES_SQL_DATA})", requete["data"])
            connect.commit()
        except Error as err:
            print(f"[MYSQL] ERREUR : {err}")
        finally:
            db.close()
            
    # FETCH = {
    #     "table": "user", #nom de la table
    #     "condition": ["lastname = %s", "id > 4"], #CONDITION
    #     "data": ["LABETE"] #DATA DANS L'ORDRE de %s
    # }
    
    # FETCH = {
    #     "table": "user", #nom de la table
    #     "condition": None, #PAS DE CONDITION SA FETCH TOUTE LA TABLE
    #     "data": [] #DATA DANS L'ORDRE de %s
    # }
            
    def FetchAll(self, requete):
        connect = self.database
        if not connect:
            return
        db = connect.cursor()
        try:
            if requete["condition"] == None:
                db.execute(f"SELECT * FROM {requete['table']}")
                result = db.fetchall()
                return result
            else:
                VALUES_SQL_CONDITION = self.ConstructCondition(requete)
                db.execute(f"SELECT * FROM {requete['table']} WHERE {VALUES_SQL_CONDITION}", requete["data"])
                result = db.fetchall()
                return result    
        except Error as err:
            print(f"[MYSQL] ERREUR : {err}")
        finally:
            db.close()
            
        
        