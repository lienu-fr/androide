# config.py — tous les réglages du projet

# Audio
FREQUENCE_ECHANTILLONNAGE = 16000  # Hz, ce qu'attend Whisper

# Oreille (reconnaissance vocale)
MODELE_WHISPER = "small"   # tiny < base < small < medium : plus gros = plus précis mais plus lent
LANGUE = "fr"

# Cerveau (modèle de langage)
MODELE_LLM = "llama3.2:3b"  # bon en français et léger
NOM_ROBOT = "Nova"

# Voix (synthèse vocale)
MODELE_VOIX = "modeles/fr_FR-siwis-medium.onnx"