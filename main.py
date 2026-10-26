# main.py — boucle principale du robot
import time

import actions
from cerveau import Cerveau
from config import NOM_ROBOT
from micro import enregistrer
from oreille import transcrire
from voix import parler

MOTS_ARRET = ("au revoir", "éteins-toi")


def main():
    cerveau = Cerveau()
    print(f"\n{NOM_ROBOT} est prêt. Dis « au revoir » pour l'éteindre.\n")
    parler("Je suis prêt.")

    while True:
        audio = enregistrer()

        t0 = time.perf_counter()
        texte = transcrire(audio)
        if not texte:
            print("(je n'ai rien entendu)")
            continue
        print(f"Toi : {texte}")

        t1 = time.perf_counter()
        geste, reponse = cerveau.repondre(texte)
        t2 = time.perf_counter()
        print(f"{NOM_ROBOT} [{geste}] : {reponse}")
        print(f"   (oreille {t1 - t0:.1f} s | cerveau {t2 - t1:.1f} s)")

        actions.executer(geste)
        parler(reponse)

        if any(mot in texte.lower() for mot in MOTS_ARRET):
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:  # Ctrl+C
        print("\nArrêt manuel.")