from log.log import SUCCES, ERROR
from user.UserManager import User
from database.MySQLControl import MySQLController
DATABASE = MySQLController()

def Register(Database, DATA):
    user = DATABASE.GetUserExiste(DATA[2])
    if len(user) > 0:
        ERROR("LEBONCOIN REGISTER", "Adresse email déja existante !")
    else:
        DATABASE.CreateUser(DATA)
        return User(DATA)

def Login(LOGIN):
    user = DATABASE.GetUserExiste(LOGIN[0])
    if len(user) > 0:
        for id, first, last, email, passw in user:
            if LOGIN[1] == passw:
                SUCCES("LEBONCOIN LOGIN", f"Content de vous revoir Monsieur {first} !")
                DATA = [first, last, email, passw]
                return True, User(DATA)
            else:
                return False, "Adresse e-mail ou mot de passe incorrect."
    else:
        return False, "Adresse e-mail ou mot de passe incorrect."