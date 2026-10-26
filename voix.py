# voix.py — lit un texte à voix haute
import io
import wave

import sounddevice as sd
import soundfile as sf
from piper import PiperVoice

from config import MODELE_VOIX

print("Chargement de la voix...")
_voix = PiperVoice.load(MODELE_VOIX)


def parler(texte: str):
    """Synthétise le texte et le joue sur les haut-parleurs (bloquant)."""
    if not texte:
        return
    # On fabrique le fichier WAV en mémoire vive, sans l'écrire sur le disque
    tampon = io.BytesIO()
    with wave.open(tampon, "wb") as fichier_wav:
        _voix.synthesize_wav(texte, fichier_wav)
    tampon.seek(0)  # on rembobine avant de relire
    audio, frequence = sf.read(tampon, dtype="float32")
    sd.play(audio, frequence)
    sd.wait()


if __name__ == "__main__":
    parler("Bonjour ! Je suis prêt. Mes moteurs arrivent bientôt.")