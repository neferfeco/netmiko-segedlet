"""
Netmiko bemutató: eszközön futó OS automatikus felderítésének használata (a detektálás idejének mérésével)

A szkript SSH-n keresztül csatlakozik egy Cisco IOS eszközhöz, kideríti a rajta futó OS típusát, majd ezt az információt felhasználva újra csatlakozik az eszközhöz és végrehajtja az eszköznév lekérdezését.
"""
import time

# A Netmiko könyvtár importálása.
from netmiko import ConnectHandler, SSHDetect


# =========================================================
# GLOBÁLIS VÁLTOZÓK
# =========================================================
FELADAT_CIM = "CSATLAKOZÁS OS TÍPUS AUTOMATIKUS FELISMERÉSÉVEL"

#----------------------------------------------------------
# Csatlakozási információk
#----------------------------------------------------------
# A "device_type": "autodetect" érték jelzi, hogy a típus még nem ismert. Ezt a ConnectHandler nem tudja kezelni, csak az SSHDetect.
ESZKOZ = {
    "device_type": "autodetect",
    "host": "192.168.40.251",
    "username": "netmiko",
    "password": "netmiko"
}


# =========================================================
# FÜGGVÉNYEK
# =========================================================
def tipus_eszleles():
    try:
        kezdes = time.perf_counter()
        
        felderito = SSHDetect(**ESZKOZ)
    
        tipus = felderito.autodetect()
        
        vege = time.perf_counter()
        
        print(f"Teljes felderítési idő: {(vege - kezdes)/60:.2f} p")
        
    except Exception as ex:
        print(f"Hiba a felderítés közben.")
    finally:
        return tipus


# =========================================================
# FŐPROGRAM
# =========================================================
def main():    
    try: 
        with ConnectHandler(**ESZKOZ) as kapcsolat:
            
            cli_out = kapcsolat.send_command("show running-config | include hostname")
            print(f"Eszköznév: {cli_out.strip().split(' ')[-1]}")        

    except Exception as ex:
            print(f"[HIBA] Váratlan hiba történt!: {ex}")



if __name__ == "__main__":
    print(f"\n{'*' * 70}\n*{FELADAT_CIM:^68}*\n{'*' * 70}\n")
    
    tipus = tipus_eszleles()
    if tipus is not None:
        print(f"OS típusa: {tipus}\n")
        ESZKOZ["device_type"] = tipus        
        
        main()

    print(f"\n{'BYE-BYE!':_>70}\n")


