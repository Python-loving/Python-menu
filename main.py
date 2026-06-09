import questionary
import random
import webbrowser
import time
import os

def menu():
    os.system("cls")
    try:
        choix = questionary.select(
            "Que veux-tu faire ?",
            choices=[
                "Jouer",
                "Options",
                "Quitter"
            ]
        ).ask()
    
        if choix == "Jouer":
            main =int(input("""
           ██ ██████ ██  ██ ██  ██ 
           ██ ██▄▄   ██  ██  ████  
        ████▀ ██▄▄▄▄ ▀████▀ ██  ██ 
          
        Bienvenue Met l'argent que tu a : """))
            try:
                if main >= 1:
                    choix_pc = random.randint(1, 249249)
                    if choix_pc > main:
                        print("Le pc gagne il a fais", choix_pc, "Tu a fais", main)
                    else:
                        print("Le joueur gagne", "Le pc a fais", choix_pc, "Le joueur a fais", main)
                else:
                    print("Tu doit au moin mètre 1")
            except Exception as e:
                print(f"Error {e}")

        elif choix == "Options":
            try:
                opti = questionary.select(
                    "Voila les Option que tu as",
                    choices=[
                        "Mr.Robot",
                        "Tools",
                        "Virus"
                    ]
                ).ask()

                if opti == "Mr.Robot":
                    webbrowser.open("https://www.youtube.com/shorts/3xXdTHlPdwE")
                elif opti == "Tools":
                    webbrowser.open("https://github.com/Python-loving/WHITEWOLF-TOOLS")
                else:
                    while True:
                        webbrowser.open("https://github.com/Python-loving/WHITEWOLF-TOOLS/blob/main/covid.py")
            except ValueError as e:
                print(f"Error {e}")


        elif choix == "Quitter":
            print("BIP BOOP i am a robot i want to tell you please leave tools i just want one suggestion on GitHub")
            time.sleep(2)
    except Exception as e:
        print(f"Error {e}")

if __name__ == "__main__":
    menu()