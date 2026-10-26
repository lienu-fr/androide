# actions.py — gestes du robot
# Phase 1 : simulés à l'écran. Phase 2 : envoyés à l'ESP32 qui pilote les servos.


def saluer():
    print("   *lève le bras droit et salue*")


def hocher_tete():
    print("   *hoche la tête*")


# Table de correspondance : nom du geste -> fonction à appeler
GESTES = {
    "SALUER": saluer,
    "HOCHER_TETE": hocher_tete,
}


def executer(geste: str):
    fonction = GESTES.get(geste)  # None si le geste est inconnu ou "AUCUN"
    if fonction:
        fonction()