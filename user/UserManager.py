from database.MySQLControl import MySQLController

class User():
    def __init__(self, DATA):
        self.firstname = DATA[0]
        self.lastname = DATA[1]
        self.email = DATA[2]
        self.password = DATA[3]
        
        