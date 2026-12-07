# kinetix-agents

Les agents et le contexte communs de l'équipe Kinetix (INSA Toulouse, 5-SDBD, projet intégrateur « Sport Video Analysis & Tracking »). Le dépôt est un **plugin** que chacun installe une fois dans Claude (app desktop, Cowork, claude.ai ou Claude Code) : tout le monde travaille avec le même contexte, les mêmes règles et les mêmes spécialistes.

## Ce que contient le plugin `kinetix`

| Élément | Rôle | Où il marche |
|---|---|---|
| Skill `kinetix` | L'**orchestrateur** : contexte commun, règles d'or, répartition vers les spécialistes | Partout |
| Skills `kinetix-vision`, `kinetix-backend`, `kinetix-infra`, `kinetix-front`, `kinetix-redaction` | Les consignes de chaque spécialiste | Partout |
| Agents `vision-ia`, `backend-api`, `infra-devops`, `front-kinetix`, `redaction-insa` | Les spécialistes qui travaillent de leur côté et rendent un résultat | Cowork et Claude Code |
| Skill `point-sprint-kinetix` | Le point du lundi (Jira + GitHub en lecture seule) | Partout |
| Skill `journal-de-bord` | L'entrée de journal de bord en 3 lignes (Fait / En cours / Suite), depuis Jira et Git | Partout |

Dans le chat (web ou desktop), les agents apparaissent grisés : ce sont les skills du même domaine qui prennent le relais.

## Installer (une fois par personne)

**App Claude (desktop, Cowork, web)** : Customize → Plugins → Add marketplace → `insa-sdbd-kinetix/kinetix-agents` → installer **kinetix**. Le plugin est rattaché à votre compte : il est aussi disponible dans le chat et dans Claude Code.

**Claude Code** (si besoin) :
```
/plugin marketplace add insa-sdbd-kinetix/kinetix-agents
/plugin install kinetix@kinetix-agents
```

Pour Jira et Confluence, chacun connecte le connecteur Atlassian à son propre compte (Customize → Connectors).

## Utiliser

- **Parler normalement** : « Où on en est sur le ballon ? », « Prépare la PR pour figer la version de l'API ». L'orchestrateur lit Jira, GitHub et Confluence, puis répond ou délègue.
- **Appeler un spécialiste** : « Demande à l'agent infra-devops de vérifier le déploiement de la passerelle ». Dans Claude Code : `@agent-infra-devops …`.
- **Le point du lundi** : `/point-sprint-kinetix` (ou « fais le point du lundi »).
- **Le journal de bord** : `/journal-de-bord` (ou « fais mon journal de bord », « journal de l'équipe »).

Règles communes : rien n'est modifié (Jira, Confluence, GitHub, VM) sans votre accord ; aucun secret dans les réponses ni dans ce dépôt.

## Contribuer (ajouter ou améliorer un agent)

Une modification = une PR, relue par un autre membre (Vivien pour la technique, Clément pour l'organisation).

1. Créer une branche : `git checkout -b feature/agents-<sujet>`
2. Modifier ou ajouter :
   - un agent : `plugins/kinetix/agents/<nom>.md` (en-tête `name`, `description` avec des exemples, `model: inherit`, `color`) ;
   - ses consignes pour le chat : `plugins/kinetix/skills/kinetix-<domaine>/SKILL.md` ;
   - le contexte commun : `plugins/kinetix/skills/kinetix/references/` ;
   - un nouvel agent doit aussi apparaître dans le tableau « Répartition » de `plugins/kinetix/skills/kinetix/SKILL.md`.
3. Augmenter la version (`0.1.0` → `0.2.0`) **au même endroit dans** `plugins/kinetix/.claude-plugin/plugin.json` **et** `.claude-plugin/marketplace.json`.
4. Vérifier : `python scripts/valider.py` (la CI le relance sur la PR).
5. Commit, push, PR, relecture, fusion.

Après la fusion, chacun récupère la nouvelle version : dans l'app, Customize → Plugins (mise à jour de la marketplace `kinetix-agents`) ; dans Claude Code, `/plugin marketplace update kinetix-agents`.

## Ce qui ne va jamais dans ce dépôt

Mots de passe, clés SSH, jetons, contenus de `.env`, adresses IP publiques des VM, vidéos et données sous licence. Le dépôt est public.
