"""
Netmiko bemutató: művelet végzése több eszközön.
Minden eszköz eltérő IP-címmel, de azonos csatlakozási információkkal rendelkezik!

A szkript egymás után, SSH-n keresztül csatlakozik egy-egy Cisco IOS eszközhöz, majd végrehajtja rajtuk ugyanazt a műveletsort:
- eszköznév lekérdezése
- konzol jelszavas védelmének beállítása
- konzol beállítások lekérdezése.
"""

# A Netmiko könyvtár importálása.
from netmiko import ConnectHandler


# =========================================================
# GLOBÁLIS VÁLTOZÓK
# =========================================================
FELADAT_CIM = "MŰVELETVÉGZÉS TÖBB ESZKÖZÖN"

#----------------------------------------------------------
# Csatlakozási információk
#----------------------------------------------------------
ESZKOZ_IPk = [
    "192.168.40.251",
    "192.168.40.252",
    "192.168.40.253"
    ]


# =========================================================
# FŐPROGRAM
# =========================================================
def main():
    print(f"\n{'*' * 70}\n*{FELADAT_CIM:^68}*\n{'*' * 70}\n")

    for ip in ESZKOZ_IPk:
        cisco_dev = {
            "device_type": "cisco_ios",
            "host": ip,
            "username": "netmiko",
            "password": "netmiko"
        }

        try: 
            with ConnectHandler(**cisco_dev) as kapcsolat:
                
                print(f"[OK] Sikeres kapcsolódás: {ip}\n")
                
                # A konfigurációs (konzol jelszó beállítás) parancsok listájának előállítása
                # A jelszó tartalmazza az eszköz IP-címének utolsó oktetjének értékét.
                # 192.168.40.11 -> jelszo-11
                parancs_lista = [
                    "line console 0",
                    f"password jelszo-{ip.split('.')[-1]}",
                    "login"
                ]

                # Eszköznév lekérdezése
                cli_out = kapcsolat.send_command("show run | include hostname")
                print(f"Eszköznév: {cli_out.strip().split(' ')[-1]}")
                
                # Konfigurációs parancsok végrehajtása
                cli_out = kapcsolat.send_config_set(parancs_lista)
                                
                # Konzol beállítások lekérdezése
                cli_out = kapcsolat.send_command("show run | section line con")
                print(f"Konzol beállítások:\n{cli_out}\n")           

        except Exception as ex:
            print(f"[HIBA] Váratlan hiba történt ({ip}): {ex}")



if __name__ == "__main__":
    main()    
    print(f"\n{'BYE-BYE!':_>70}\n")


