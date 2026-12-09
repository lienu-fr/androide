# Nova : cerveau vocal d'un robot humanoïde

Assistant vocal 100 % local (sans cloud) qui écoute, répond et choisit
un geste. Phase 1 d'un projet de robot humanoïde miniature.

Vidéo de démonstration : https://www.youtube.com/shorts/pIRExIQcjrs

## Architecture
```
micro -> oreille (faster-whisper) -> cerveau (Ollama) -> voix (Piper)
                                          -> gestes (actions.py)
```

## Choix techniques
- Local plutôt qu'API : gratuit, hors ligne, transposable sur Raspberry Pi
- Modèles quantifiés en int8 pour tourner sur processeur

## Performances mesurées
| Étape | Temps moyen |
|---|---|
| Oreille | 2,0 s |
| Cerveau | 0,7 s |

## Installation

Testé sous Windows 11. Prérequis : [Python 3.10 ou plus](https://www.python.org/downloads/), un micro et des haut-parleurs.

**1. Récupérer le projet et créer l'environnement Python**
```powershell
git clone https://github.com/lienu-fr/androide.git
cd androide
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

**2. Installer le modèle de langage**

Installer [Ollama](https://ollama.com/download), puis :
```powershell
ollama pull qwen2.5:3b
```

**3. Vérifier la voix**

Le dossier `modeles/` doit contenir `fr_FR-siwis-medium.onnx` et `fr_FR-siwis-medium.onnx.json`.
S'ils manquent, les télécharger depuis
[piper-voices](https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium).

## Utilisation

1. Vérifier qu'Ollama est lancé (icône dans la barre des tâches).
2. Dans le dossier du projet :
   ```powershell
   .venv\Scripts\python main.py
   ```
3. Appuyer sur **Entrée**, parler, puis rappuyer sur **Entrée**.
4. Dire « au revoir » pour arrêter.

Le premier échange prend plus de temps (chargement des modèles), les suivants sont rapides.

**Tester chaque module séparément**

| Commande | Ce qu'elle teste |
|---|---|
| `.venv\Scripts\python cerveau.py` | Conversation au clavier, sans micro ni voix |
| `.venv\Scripts\python micro.py` | Enregistrement et réécoute du micro |
| `.venv\Scripts\python oreille.py` | Reconnaissance vocale seule |
| `.venv\Scripts\python voix.py` | Synthèse vocale seule |

**En cas de problème**
- *Erreur de connexion à Ollama* : lancer l'application Ollama.
- *Modèle introuvable* : `ollama pull qwen2.5:3b`.
- *« Je n'ai rien entendu »* : vérifier le micro par défaut dans Paramètres > Système > Son > Entrée.

## Feuille de route
- [x] Phase 1 : cerveau vocal
- [ ] Phase 2 : tête et bras motorisés (ESP32 + servos)
- [ ] Phase 3 : jambes
- [ ] Phase 4 : robot complet

## Choix du modèle de langage

Test de mémoire : « Je m'appelle Louis. » puis « Comment je m'appelle ? »,
5 essais par configuration, mémoire remise à zéro entre chaque essai.
Seul le modèle change ; le prompt (avec exemple few-shot) est identique.

| Modèle | Score mémoire | Temps de réponse moyen |
|---|---|---|
| qwen2.5:3b | 5/5 | 0.38 s |
| llama3.2:3b | 5/5 | 0.6 s |

Avec le prompt initial (sans exemple), qwen2.5:3b échouait au test.
Conclusion : c'est l'exemple de conversation ajouté au prompt (few-shot)
qui a corrigé la mémoire, pas le changement de modèle.

Modèle retenu : qwen2.5:3b, à fiabilité égale il répond environ
35 % plus vite (0,38 s contre 0,60 s).
