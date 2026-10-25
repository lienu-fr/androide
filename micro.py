# micro.py — capture audio du micro
import numpy as np
import sounddevice as sd

from config import FREQUENCE_ECHANTILLONNAGE


def enregistrer() -> np.ndarray:
    """Enregistre entre deux appuis sur Entrée. Renvoie l'audio en float32 mono."""
    morceaux = []

    def rappel(donnees, nb_trames, temps, statut):
        # Appelée automatiquement par la carte son à chaque paquet audio
        if statut:
            print(statut)
        morceaux.append(donnees.copy())

    input("Appuie sur Entrée pour parler...")
    with sd.InputStream(samplerate=FREQUENCE_ECHANTILLONNAGE, channels=1,
                        dtype="float32", callback=rappel):
        input("Je t'écoute... (Entrée pour arrêter)")

    if not morceaux:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(morceaux).flatten()


if __name__ == "__main__":
    # Test autonome du module : python micro.py
    audio = enregistrer()
    duree = len(audio) / FREQUENCE_ECHANTILLONNAGE
    print(f"{duree:.1f} s enregistrées, volume max : {np.abs(audio).max():.2f}")
    print("Lecture...")
    sd.play(audio, FREQUENCE_ECHANTILLONNAGE)
    sd.wait()