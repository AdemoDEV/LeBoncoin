def ERROR(title: str, msg : str):
    ORANGE = "\033[33m"
    RED = "\033[31m"
    BOLD = "\033[1m"
    RESET = "\033[0m"
    print(f"{BOLD}{ORANGE}{title}{RESET} {BOLD}{RED}[ERREUR]{RESET} {msg}")
    
def SUCCES(title: str, msg: str):
    ORANGE = "\033[33m"
    GREEN = "\033[32m"
    BOLD = "\033[1m"
    RESET = "\033[0m"
    print(f"{BOLD}{ORANGE}{title}{RESET} {BOLD}{GREEN}[ERREUR]{RESET} {msg}")
