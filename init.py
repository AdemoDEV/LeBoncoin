from database.MySQL import MySQL
from database.MySQLControl import MySQLController
from menu.Main import LeBonCoinMenu
import user.User as User
        
if __name__ == "__main__":
    DatabaseControl = MySQLController()    
    LeBonCoinMenu().run()
    print("INIT")