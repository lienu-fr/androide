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
| Oreille | x,x s |
| Cerveau | x,x s |

## Installation
(les commandes de l'étape 0)

## Feuille de route
- [x] Phase 1 : cerveau vocal
- [ ] Phase 2 : tête et bras motorisés (ESP32 + servos)
- [ ] Phase 3 : jambes
- [ ] Phase 4 : robot complet