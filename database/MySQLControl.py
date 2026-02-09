
from database.MySQL import MySQL

class MySQLController():
    def __init__(self):
        self.DATABASE = MySQL()
        
    def GetUserExiste(self, email):
        SQL = "SELECT * FROM user WHERE email = %s"
        DATA = (email, )
        result = self.DATABASE.QueryFetch(SQL, DATA)
        return result
        
    def CreateUser(self, DATA):
        SQL = "INSERT INTO user (firstname, lastname, email, password) VALUES (%s, %s, %s, %s)"
        DATA = (DATA[0], DATA[1], DATA[3], DATA[4])
        self.DATABASE.QueryExecute(SQL, DATA)