# cerveau.py — choisit la réponse (et le geste) avec un LLM local
import re

import ollama

from config import MODELE_LLM, NOM_ROBOT

GESTES = ["SALUER", "HOCHER_TETE", "AUCUN"]

PROMPT_SYSTEME = f"""Tu es {NOM_ROBOT}, un petit robot humanoïde construit par Louis, un étudiant.
Tu parles français avec des phrases courtes et naturelles, car tes réponses sont lues à voix haute.
Réponds en 1 à 3 phrases maximum. Pas d'émojis, pas de listes, pas de markdown.
Commence TOUJOURS ta réponse par un geste entre crochets, parmi : [SALUER], [HOCHER_TETE], [AUCUN].
Utilise [SALUER] quand on te dit bonjour ou au revoir, [HOCHER_TETE] quand tu es d'accord."""


class Cerveau:
    def __init__(self):
        self.historique = [{"role": "system", "content": PROMPT_SYSTEME}]

    def repondre(self, texte: str) -> tuple[str, str]:
        """Renvoie (geste, réponse) pour le texte reçu."""
        self.historique.append({"role": "user", "content": texte})
        reponse = ollama.chat(model=MODELE_LLM, messages=self.historique)
        brut = reponse["message"]["content"].strip()
        self.historique.append({"role": "assistant", "content": brut})
        self._limiter_memoire()
        return self._extraire_geste(brut)

    def _extraire_geste(self, brut: str) -> tuple[str, str]:
        # Cherche un [GESTE] au tout début de la réponse
        m = re.match(r"\s*\[([A-Z_]+)\]\s*", brut)
        if m and m.group(1) in GESTES:
            return m.group(1), brut[m.end():].strip()
        # Le modèle n'a pas respecté le format : on nettoie et on continue
        return "AUCUN", re.sub(r"\[[A-Z_]+\]", "", brut).strip()

    def _limiter_memoire(self, max_messages: int = 20):
        # Garde le prompt système + les 20 derniers messages
        if len(self.historique) > max_messages + 1:
            self.historique = [self.historique[0]] + self.historique[-max_messages:]


if __name__ == "__main__":
    # Test au clavier, sans micro ni voix
    cerveau = Cerveau()
    while True:
        texte = input("Toi : ")
        if texte.lower() in ("quit", "exit"):
            break
        geste, reponse = cerveau.repondre(texte)
        print(f"[{geste}] {NOM_ROBOT} : {reponse}")