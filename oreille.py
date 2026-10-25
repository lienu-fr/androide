# oreille.py — transforme l'audio en texte
import numpy as np
from faster_whisper import WhisperModel

from config import MODELE_WHISPER, LANGUE

# Chargé UNE seule fois, à l'import : c'est l'opération la plus lente
print(f"Chargement de l'oreille ({MODELE_WHISPER})...")
_modele = WhisperModel(MODELE_WHISPER, device="cpu", compute_type="int8")


def transcrire(audio: np.ndarray) -> str:
    """Renvoie le texte prononcé dans l'audio (chaîne vide si rien)."""
    if len(audio) < 8000:  # moins de 0,5 s : rien d'exploitable
        return ""
    segments, _ = _modele.transcribe(audio, language=LANGUE, vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip()


if __name__ == "__main__":
    import time
    from micro import enregistrer

    audio = enregistrer()
    debut = time.perf_counter()
    texte = transcrire(audio)
    print(f"Tu as dit : « {texte} » ({time.perf_counter() - debut:.1f} s)")