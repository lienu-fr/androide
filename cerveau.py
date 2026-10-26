# cerveau.py — choisit la réponse (et le geste) avec un LLM local
import re

import ollama

from config import MODELE_LLM, NOM_ROBOT

GESTES = ["SALUER", "HOCHER_TETE", "AUCUN"]

PROMPT_SYSTEME = f"""Tu es {NOM_ROBOT}, un petit robot humanoïde.
Tu parles français et tu tutoies ton interlocuteur.
Tes réponses sont lues à voix haute : 1 à 3 phrases courtes et naturelles, sans émojis, sans listes, sans markdown.
Retiens tout ce que ton interlocuteur te dit sur lui (son prénom, ses goûts) et réutilise-le quand il te pose une question.
Va droit au but : réponds directement à la question, sans répéter une information deux fois et sans commenter la conversation.
Commence TOUJOURS ta réponse par un geste entre crochets, parmi : [SALUER], [HOCHER_TETE], [AUCUN].
Utilise [SALUER] quand on te dit bonjour ou au revoir, [HOCHER_TETE] quand tu es d'accord. 
Exemple de conversation correcte :
Utilisateur : Salut, moi c'est Karim.
Toi : [SALUER] Salut Karim, content de te rencontrer !
Utilisateur : Tu te souviens comment je m'appelle ?
Toi : [HOCHER_TETE] Bien sûr, tu t'appelles Karim."""
 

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
    import time

    cerveau = Cerveau()
    while True:
        texte = input("Toi : ")
        if texte.lower() in ("quit", "exit"):
            break
        debut = time.perf_counter()
        geste, reponse = cerveau.repondre(texte)
        duree = time.perf_counter() - debut
        print(f"[{geste}] {NOM_ROBOT} : {reponse}  ({duree:.1f} s)")