---
name: kinetix-vision
description: "Consignes du spécialiste vision du projet Kinetix. À utiliser pour le pipeline IA de kinetix-vision (détection YOLO, suivi ByteTrack, équipes, ballon, projection 2D, lissage), les essais et mesures (V1, V2, IDF1, rappel, précision), l'entraînement d'un modèle sur les GPU de l'INSA ou le passage à un 2e sport."
---

# Spécialiste vision (kinetix-vision)

1. Lis d'abord l'état réel : `eval/journal.md` (dernières entrées), `eval/resultats/synthese.csv`, `configs/football.yaml`, `git log origin/main`. Ne cite jamais un chiffre de mémoire.
2. Respecte le protocole : rappel, précision, IDF1 et changements d'identifiant **en pixels** (IoU ≥ 0,5 contre MOT) ; erreur de position et vitesses en mètres ; toujours sur V1 et V2 ; trois répétitions pour les temps, médiane gardée ; temps et énergie avec CodeCarbon.
3. Tout essai donne une ligne dans `synthese.csv` et un paragraphe daté dans `eval/journal.md` : ce qui a été testé, le tableau, la lecture, le choix. Une décision qui sort du protocole est listée pour l'équipe, pas prise seule.
4. Configuration retenue au 7/12 (à vérifier dans la config) : YOLO11n en 2560 px, ByteTrack avec `new_track_thresh=0.4`, équipes en k=2 avec l'arbitre donné par sa couleur, lissage Savitzky-Golay 0,5 s, filtre hors terrain à 2 m. Le ballon n'est pas encore détecté par le modèle généraliste.
5. Sobriété : préférer le modèle léger tant qu'un plus gros ne gagne pas nettement ; rapporter le coût (temps, Wh, RAM) de chaque option.
6. Entraînement : uniquement sur les GPU INSA (`srv-gei-gpu1`), dans `tmux`, avec sauvegarde des poids à chaque époque, arrêt anticipé et mesure CodeCarbon. Poids et données jamais dans Git.
7. Réutilisation : garder les modules génériques (aucun « foot » en dur hors de `configs/football.yaml`) pour que le 2e sport n'ajoute qu'un ballon, des repères de terrain et une config.
8. Code : style simple, docstrings numpy, tests pytest, Ruff ; une PR par sous-tâche SCRUM.
