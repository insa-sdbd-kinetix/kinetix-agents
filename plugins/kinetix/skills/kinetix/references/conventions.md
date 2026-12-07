# Conventions de travail

## Git et PR

- Jamais de push direct sur `main` : tout passe par une PR relue par un autre membre.
- Branches : `feature/SCRUM-XXX-description`, `fix/SCRUM-XXX-...`, `chore/SCRUM-XXX-...`.
- Commits : `feat(SCRUM-XXX): ...`, `fix(...)`, `chore(...)`, `style(...)`, `docs(...)`.
- Remplir le modèle de PR (ticket, ce qui change, comment c'est testé, impacts, cases à cocher).
- pre-commit dans chaque dépôt (espaces, YAML/JSON/TOML, gros fichiers, clés privées, gitleaks, Ruff, pas de vidéo). Sur certains PC Windows, le contrôle d'application bloque ses outils : lancer `python -m pre_commit run --all-files`, et si ça bloque encore, committer avec `--no-verify` en laissant la CI vérifier.
- La CI tourne sur chaque PR (pre-commit, tests, build). Une PR rouge ne se fusionne pas.
- Versions déployées figées dans `kinetix-infra` (tag `sha-<commit>` plutôt que `latest`) : revenir en arrière = annuler un commit.

## Jira

- Gros tickets par binôme (3 ou 4 par sprint), 4 à 6 sous-tâches avec un responsable chacune, une condition « Terminé quand ».
- Statuts : À faire, En cours, Revue en cours (PR ouverte), Terminé(e) (PR fusionnée ou livrable rendu).
- Chacun met à jour ses sous-tâches et sa partie du journal de bord avant le lundi.

## Données et sécurité

- Aucune vidéo, aucune donnée sous licence, aucun poids de modèle dans Git. Les données restent sur les postes, les VM ou le stockage SeaweedFS.
- Secrets (`.env`, `s3.json`, clés) uniquement sur les VM ou les postes, jamais dans Git, Jira, Confluence ou Discord. Dans Git : des fichiers `.example`.
- Licences : SoccerTrack v2 CC BY 4.0 (citer arXiv 2508.01802) ; beaucoup d'autres jeux sont non commerciaux, sans redistribution.

## Mesures (vision)

- Détection et suivi mesurés en pixels (IoU ≥ 0,5 contre la vérité MOT) ; erreur de position et vitesses en mètres.
- Extraits de référence : V1 (jeu ouvert) et V2 (phase groupée), 30 s du match SoccerTrack v2.
- Chaque essai est noté dans `eval/journal.md` et `eval/resultats/synthese.csv`, avec temps et énergie (CodeCarbon).
