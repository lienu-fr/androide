# Nova — cerveau vocal d'un robot humanoïde

Assistant vocal 100 % local (sans cloud) qui écoute, répond et choisit
un geste. Phase 1 d'un projet de robot humanoïde miniature.

[Vidéo de démonstration](lien)

## Architecture
micro -> oreille (faster-whisper) -> cerveau (Ollama) -> voix (Piper)
                                          -> gestes (actions.py)

## Choix techniques
- Local plutôt qu'API : gratuit, hors ligne, transposable sur Raspberry Pi
- Modèles quantifiés en int8 pour tourner sur processeur

## Performances mesurées
| Étape | Temps moyen |
|---|---|
| Oreille | 2,0 s |
| Cerveau | 0,7 s |

## Installation
(les commandes de l'étape 0)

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