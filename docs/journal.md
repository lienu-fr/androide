# Journal de bord — Androïde

> Entrées des séances du 25 et 26 octobre reconstituées après coup
> à partir de l'historique Git. Tenu en direct à partir de la phase 2.

## 2026-10-25 — Étape 0 : mise en place
- Fait : dépôt GitHub, structure du projet, environnement virtuel, dépendances
- Problème : `pip install -r requirements.txt` ne faisait rien
- Cause : fichier requirements.txt vide (créé puis pas rempli / pas enregistré)
- Solution : contenu ajouté et enregistré, installation relancée
- Appris : le rôle de requirements.txt (projet installable en une commande),
  fusion du .gitignore généré par GitHub avec mes propres règles

## 2026-10-25 — Étape 1 : micro
- Fait : capture audio en push-to-talk (sounddevice)
- Problème : `ModuleNotFoundError: sounddevice` avec le bouton « Run Code »
- Cause : l'extension Code Runner utilise le Python global, pas le .venv,
  et ne gère pas la saisie clavier (input)
- Solution : lancer les scripts dans le terminal avec le .venv activé,
  interpréteur .venv sélectionné dans VS Code
- Appris : isolation des environnements virtuels

## 2026-10-25 — Étape 2 : oreille
- Fait : transcription avec faster-whisper, modèle small, quantifié int8
- Problème : avertissements Hugging Face (symlinks, requêtes non authentifiées)
  pendant le premier téléchargement du modèle
- Solution : rien à corriger, ce sont des warnings et non des erreurs
- Appris : distinguer un warning d'une erreur (Traceback)
- Mesure : 2 s par phrase

## 2026-10-25 — Étape 3 : cerveau
- Fait : LLM local qwen2.5:3b via Ollama, mémoire de conversation,
  sortie structurée [GESTE] + réponse
- Appris : un LLM n'a pas de mémoire (historique renvoyé à chaque appel),
  prompt système, validation des sorties de l'IA
- Mesure : moins d'1 s par réponse

## 2026-10-26 — Étapes 4 et 5 : voix et boucle complète
- Fait : synthèse vocale Piper (voix fr_FR-siwis-medium), boucle complète,
  gestes simulés, tag v0.1
- Mesure : temps total d'un échange ??? s
- Prochaine fois : README, vidéo de démo

## 2026-10-26 — Tests de la boucle complète et correction de la mémoire
- Fait : scénario de test en 8 échanges (geste, personnalité, mémoire,
  silence, arrêt)
- Problème : test 6 échoué, « Comment je m'appelle ? » -> « je ne peux pas
  savoir ton nom »
- Diagnostic :
  - test du cerveau seul au clavier : échec aussi, donc l'oreille est hors de cause
  - le modèle citait « Louis » dans sa réponse tout en disant ne pas le connaître,
    donc la mémoire fonctionne, c'est le modèle qui raisonne mal
  - ambiguïté dans le prompt : « construit par Louis » mélangeait créateur
    et interlocuteur
- Corrections, dans l'ordre :
  1. Prompt clarifié (tutoiement, consignes de mémoire) : prénom retrouvé,
     mais phrase bancale et vouvoiement
  2. Exemple de conversation ajouté au prompt (few-shot) + modèle remplacé
     par llama3.2:3b : réponse correcte
  3. Consigne « va droit au but » : suppression des répétitions
- Résultat : « Oui, tu m'as déjà dit, tu t'appelles Louis. » Test validé
- Mesures : oreille 2 s | cerveau 0.7 s
- Appris : un petit modèle imite mieux un exemple qu'il ne suit une règle ;
  chaque consigne du prompt a des effets de bord, il faut retester après
  chaque modification
- Prochaine fois : README et vidéo de démo

- Test comparatif (5 essais chacun) : qwen2.5:3b 5/5 en 0,38 s,
  llama3.2:3b 5/5 en 0,60 s. Le few-shot était la vraie correction.
  Modèle conservé : qwen2.5:3b
- Appris : changer deux choses en même temps empêche de savoir laquelle
  a fonctionné