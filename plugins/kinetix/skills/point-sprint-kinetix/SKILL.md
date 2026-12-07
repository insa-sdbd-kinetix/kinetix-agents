---
name: point-sprint-kinetix
description: "À lancer chaque lundi avant la réunion du projet intégrateur Sport Video Analysis & Tracking (Kinetix) : bilan depuis Jira, les dépôts GitHub et les infos du Scrum Master, puis ajustement ou création des tickets du sprint."
---

# Point du lundi — Projet intégrateur Kinetix

Le Scrum Master (ou un membre de l'équipe) appelle cette skill chaque lundi juste avant la réunion d'équipe. Objectif : savoir où en est le sprint, puis proposer les tickets à ajuster ou à créer.

Trois sources :
- **Jira**, que tu lis toi-même ;
- **les dépôts GitHub** de l'organisation `insa-sdbd-kinetix`, que tu lis toi-même, **en lecture seule** (étape 1 bis) ;
- **la personne qui t'appelle**, qui complète : ce qui n'est pas encore poussé, les blocages, les décisions, le hors-code.

Sur GitHub, tu ne fais **jamais** rien d'autre que lire : pas de push, pas de commentaire, pas de PR, pas de suppression de branche. **Rien n'est créé, modifié ou supprimé dans Jira ou Confluence sans un « go » explicite.**

Réponds en français, de façon courte et concrète. Ce qui change chaque semaine (avancement, binômes, tickets en cours) se lit toujours en direct : ne te fie jamais à une ancienne version. Le contexte stable (équipe, calendrier, jalons, infra) est dans le skill `kinetix` (fichier `references/contexte.md`).

## Règles pour les tickets

1. **3 à 4 gros tickets par sprint**, pas plus. Chacun confié à un **binôme**, un trinôme au maximum, jamais 4 personnes.
2. Chaque gros ticket contient : un titre qui dit le résultat attendu ; le binôme et le jalon (epic) ; une échéance ; une condition « Terminé quand… » vérifiable ; **4 à 6 sous-tâches**, une ligne claire chacune, avec **un responsable par sous-tâche**.
3. Un gros ticket doit pouvoir se terminer dans le sprint. Trop gros : le couper.
4. On ne détaille **que le sprint suivant**. Les jalons donnent le cap, pas des tickets à l'avance.
5. Jira n'accepte qu'une personne assignée : le ticket va au référent du binôme, chaque sous-tâche à son responsable.
6. Les échéances INSA, les rappels SAE et un ticket « Journal de bord » par sprint (une sous-tâche par personne) restent dans les sprints.
7. Avant de supprimer des tickets, exporter leur titre et leur objectif dans la page Confluence « Réserve d'idées » (dossier « 1 · Pilotage du projet »).

## Déroulé

### Étape 0 — Quel lundi ?
Lis le sprint actif dans Jira. Si sa date de fin tombe aujourd'hui ou est dépassée : **lundi de fin de sprint**. Sinon : **lundi de point d'étape**. Annonce-le en une ligne.

### Étape 1 — Lire Jira
Dans le projet SCRUM, récupère les tickets et sous-tâches du sprint actif : statut, assigné, dernière mise à jour, commentaires. Note ce qui a changé depuis le lundi précédent, ce qui n'a pas bougé, et ce qui est en retard par rapport au jalon.

### Étape 1 bis — Lire GitHub (lecture seule)
Les dépôts sont publics : `kinetix-front`, `kinetix-backend`, `kinetix-vision`, `kinetix-infra`, `.github`, `kinetix-agents`.
1. Clone-les dans un dossier temporaire de ton environnement (`git clone --filter=blob:none https://github.com/insa-sdbd-kinetix/<dépôt>.git`), jamais dans un dossier de l'équipe.
2. Pour chaque dépôt : `git log origin/main --since=<lundi précédent>` (les commits « … (#N) » sont les PR fusionnées, avec la clé SCRUM dans le titre) et `git branch -r` (une branche non fusionnée = travail en cours ou branche oubliée).
3. Lis ce qui renseigne l'avancement : `kinetix-vision/eval/journal.md`, `eval/resultats/synthese.csv`, les `compose.yaml` de `kinetix-infra` (ce qui est déployé, versions figées ou `latest`), les workflows, les README.
4. Croise avec Jira : PR fusionnée dont la sous-tâche n'est pas « Terminé(e) », sous-tâche « Terminé(e) » sans trace dans Git, dépôt immobile alors que son ticket est en cours.
5. L'API GitHub (PR ouvertes, état de la CI) n'est en général pas accessible : n'en déduis pas qu'il n'y a pas de PR ouverte, pose la question.

### Étape 2 — Compléter avec la personne
En un seul message court, demande ce que Jira et GitHub ne montrent pas : travail en cours non poussé, PR en attente, ce qui marche ou non une fois déployé, travail hors code (documents, oral), décisions prises, changements de binômes. Si la personne t'a déjà dit de tout regarder et de proposer directement, passe au bilan et mets ces points en questions à la fin.

### Étape 3 — Bilan
Un tableau, une ligne par gros ticket : sous-tâches faites sur total, état réel d'après Git, blocages, écart au jalon. Signale chaque écart entre Jira et la réalité. Termine par les 2 ou 3 points à trancher en réunion.

### Étape 4a — Lundi de point d'étape
Propose seulement des ajustements : fermer les sous-tâches finies, corriger les statuts faux, avancer une tâche si un binôme est en avance, ajouter une sous-tâche manquante, signaler un ticket en danger avec une solution.

### Étape 4b — Lundi de fin de sprint
1. Petite rétro : ce qui a marché, ce qui n'a pas marché, une chose à changer.
2. Ce qu'on reporte, coupe ou abandonne.
3. Proposition du sprint suivant : 3 ou 4 gros tickets selon les règles, tirés du prochain jalon et des échéances INSA des deux semaines à venir, avec des binômes proposés.
4. Nom et dates du nouveau sprint.

### Étape 5 — Validation
Présente la proposition de façon compacte et **attends le « go »**. S'il y a des suppressions, donne la liste exacte et rappelle qu'elles sont définitives.

### Étape 6 — Application, après le « go » uniquement
- Fin de sprint : clôturer le sprint et créer le suivant avec ses dates.
- Créer les gros tickets (type « Tâche », parent = epic), puis leurs sous-tâches (type « Subtask »), assigner, mettre dans le sprint.
- Corriger les statuts et faire les déplacements validés.
- Relire Jira pour vérifier, puis donner la liste des tickets avec leurs liens.
- Proposer, sans le publier, un brouillon du paragraphe de la semaine pour le journal de bord.

## Repères techniques

- Jira et Confluence : site `insa-toulouse-team-xdtk1v8g.atlassian.net`, cloudId `6d66d9b8-6c2d-4470-88d8-d951d954650c`. Connecteur Atlassian en priorité. Projet SCRUM, tableau 1, champ sprint `customfield_10020`. Statuts : À faire, En cours, Revue en cours, Test, Terminé(e).
- Confluence : espace SVAAT ; dossier « 1 · Pilotage du projet » (Journal de bord, Réunions, Réserve d'idées).
