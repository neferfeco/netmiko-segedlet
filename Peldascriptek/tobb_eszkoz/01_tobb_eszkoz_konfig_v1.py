"""
Netmiko bemutató: művelet végzése több eszközön.
Eszközönként eltérő satlakozási információkkal.

A szkript egymás után, SSH-n keresztül csatlakozik egy-egy Cisco IOS eszközhöz, majd végrehajtja rajtuk ugyanazt a műveletsort:
- helyi felhasználók létrehozása
- eszköznév lekérdezése
- rendszergazda jogú (15) felhasználók lekérdezése.
"""

# A Netmiko könyvtár importálása.
from netmiko import ConnectHandler


# =========================================================
# GLOBÁLIS VÁLTOZÓK
# =========================================================
FELADAT_CIM = "MŰVELETVÉGZÉS TÖBB ESZKÖZÖN"

parancs_lista = [
    "username misi password misi",
    "username joco privilege 15 password joco",
    "username potti privilege 15 password potti",
]

# ---------------------------------------------------------
# Csatlakozási információk
# ---------------------------------------------------------
ESZKOZOK = {
    "SW1": {
        "device_type": "cisco_ios",
        "host": "192.168.40.251",
        "username": "netmiko",
        "password": "netmiko",
    },
    "SW2": {
        "device_type": "cisco_ios",
        "host": "192.168.40.252",
        "username": "sshadmin",
        "password": "sshjelszo",
    },
    "SW3": {
        "device_type": "cisco_ios",
        "host": "192.168.40.253",
        "username": "lanadmin",
        "password": "lanpass",
    },
}


# =========================================================
# FŐPROGRAM
# =========================================================
def main():
    print(f"\n{'*' * 70}\n*{FELADAT_CIM:^68}*\n{'*' * 70}\n")

    ssz = 0

    for eszkoz_nev, csatlakozasi_adatok in ESZKOZOK.items():
        try:
            with ConnectHandler(**csatlakozasi_adatok) as kapcsolat:
                print(f"[OK] Sikeres kapcsolódás: {eszkoz_nev}\n")

                # Konfigurációs parancsok végrehajtása
                cli_out = kapcsolat.send_config_set(parancs_lista)
                
                # Eszköznév lekérdezése
                cli_out = kapcsolat.send_command("show run | include hostname")

                # A kapott sor szóközök mentén darabolva az utolsó eleme
                # maga az eszköz neve ("hostname SW1" -> "SW1").
                print(f"Eszköznév: {cli_out.strip().split(' ')[-1]}\n")

                # Azok a konfigurációs sorok, amelyekben szerepel a "privilege"
                # szó, vagyis a magasabb jogosultságú felhasználók.
                cli_out = kapcsolat.send_command("show run | include privilege")
                print(f"Rendszergazdák:\n{cli_out}\n")

        except Exception as ex:
            print(f"[HIBA] Váratlan hiba történt ({eszkoz_nev}): {ex}")



if __name__ == "__main__":
    main()
    print(f"\n{'BYE-BYE!':_>70}\n")


