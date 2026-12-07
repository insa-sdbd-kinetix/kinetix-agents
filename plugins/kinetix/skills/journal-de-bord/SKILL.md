---
name: journal-de-bord
description: "Prépare l'entrée de journal de bord d'un membre de l'équipe Kinetix (ou de toute l'équipe) en 3 lignes, à partir de ses tickets Jira SCRUM et de ses commits. À utiliser pour « fais mon journal de bord », « résume ma semaine », « journal de l'équipe », « qu'est-ce que j'ai fait ce sprint »."
---

# Journal de bord en 3 lignes

But : une entrée courte, factuelle, prête à coller. Pas de roman.

## Étapes

1. **Qui et quelle période.** Par défaut : la personne qui parle (`atlassianUserInfo`) et le sprint actif. « Journal de l'équipe » : un bloc par membre. Une autre période si elle est donnée (« depuis lundi »).
2. **Jira, en une seule recherche légère.** JQL `project = SCRUM AND assignee = <accountId> AND updated >= <début de période>`, champs `summary`, `status`, `resolutiondate` seulement. Pas de lecture ticket par ticket sauf si un statut est ambigu.
3. **Commits, seulement si c'est facile.** Si un shell et les dépôts `insa-sdbd-kinetix` clonés sont disponibles : `git log --all --since=<date> --author=<nom> --oneline` dans chaque dépôt. Sinon, on s'en passe et on le dit en une phrase.
4. **Écrire les 3 lignes** (une phrase chacune, avec les numéros SCRUM) :

```
**Fait :** <ce qui est terminé, résultat concret> (SCRUM-xxx, SCRUM-yyy)
**En cours :** <ce qui avance et où ça en est> (SCRUM-zzz)
**Suite / blocage :** <prochaine étape, ou ce qui bloque et qui peut aider>
```

5. **Montrer, puis attendre.** Afficher l'entrée dans la conversation. Ne rien publier (commentaire Jira sur la sous-tâche « Journal de bord », page Confluence « Journal de bord ») sans un « go » explicite.

## Règles

- Seulement ce qui est vérifié dans Jira ou Git : rien d'inventé, pas d'adjectif creux (« gros travail sur… »).
- Un ticket passé « Terminé » sans PR ni commit visible : le signaler à part, sans le corriger.
- Aucun secret, aucune adresse IP.
- Si rien n'a bougé sur la période, l'écrire simplement : « Rien de terminé cette semaine ; en cours : … ».
