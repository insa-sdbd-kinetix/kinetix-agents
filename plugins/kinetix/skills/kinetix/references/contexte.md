# Contexte stable du projet Kinetix

> Cadre du projet, état au 7/12/2026. L'avancement se lit toujours en direct (Jira, GitHub, Confluence).

## Le projet

- INSA Toulouse, 5-SDBD, projet intégrateur 2026-2027, sujet 2 « Sport Video Analysis & Tracking ». Équipe 2 sur 6.
- But : à partir d'une vidéo de match, détecter et suivre les joueurs et le ballon, les projeter sur un terrain 2D, rejouer le match et calculer des indicateurs. L'interface s'appelle **Kinetix**.
- Route : **un sport entièrement (le football), puis réutiliser** pour basket, volley, tennis. Communs : détection des joueurs, suivi, équipes, projection, indicateurs, relecture, API, infra. Par sport : détecteur de ballon, repères du terrain, fichier de config.
- Règle de tournage : caméra fixe, plan large, vue en hauteur, terrain entier visible. Exclus : caméra TV qui suit l'action, drones, plans serrés.

## Équipe

| Personne | Rôle |
|---|---|
| Clément Ospital | Scrum Master |
| Thibault Rébeillé | Product Owner |
| Vivien Bernard-Nicod | Tech Lead (architecture, VM) |
| Marie-Anne Ambeault | Développeuse (éco-conception, documents) |
| Efe Inkaya | Développeur |
| Yahya Misbahi | Développeur (pipeline vision) |

Les binômes changent à chaque sprint : les lire dans Jira.

## Calendrier

Réunion tous les lundis. Sprints de 2 semaines qui finissent un lundi. Vacances : 19/12 → 3/1.

| Sprint | Dates |
|---|---|
| S3 | 23/11 → 7/12 |
| S4 | 7/12 → 18/12 |
| S5 | 4/1 → 18/1 |
| S6 | 18/1 → 28/1 |

Jalons : pipeline IA et front qui marche 18/12 · back sur les VM début janvier · MVP intégré semaine du 4/1 · bêta 19/1.
Rendus INSA : document de conception J2 semaine 50 (11/12) · point d'étape 5 pages en anglais 7/1 · rapport final 25/1 · slides 27/1 · soutenance 28/1. Remises individuelles SAE : semaines 51 et 4.

## Dépôts GitHub (organisation `insa-sdbd-kinetix`, publics)

| Dépôt | Contenu |
|---|---|
| `kinetix-front` | Application React + Vite + TypeScript (dossier `kinetix/`), contrat `kinetix/docs/api.md`, direction artistique |
| `kinetix-backend` | Services `api` (FastAPI, en ligne), `auth`, `converter`, `export` (à venir), `docs/architecture.md` (architecture de référence) |
| `kinetix-vision` | Pipeline IA (`run.py`, `vision/modules/`, `configs/football.yaml`), protocole et journal d'essais `eval/journal.md`, `eval/resultats/synthese.csv` |
| `kinetix-infra` | Un `compose.yaml` par VM dans `instances/`, workflow de déploiement de la passerelle |
| `.github` | Modèle de PR commun, CI Python réutilisable |
| `kinetix-agents` | Ce plugin |

## Infrastructure (OpenStack INSA, 24 vCPU / 24 Go, pas de GPU)

| VM | Alias SSH | Rôle |
|---|---|---|
| passerelle | `vm-passerelle` | Seule IP publique. Caddy (ports 80/443), API, runner GitHub (étiquette `passerelle`) |
| data | `vm-data` | PostgreSQL 17 (`/srv/postgresql`), Redis 7, SeaweedFS S3 (`/srv/objets`, port 8333) |
| vision | `vm-vision` | Pipeline IA (8 vCPU) |
| traitement | `vm-traitement` | Conversion et exports (à venir) |

- Accès SSH : chacun sa clé, rebond par la passerelle (`ProxyJump`), config dans `~/.ssh/config`. Les adresses sont dans cette config, pas ici.
- Réseau : groupe `gpe-kinetix` sur les 4 VM (SSH, ping, et 5432/6379/8333 entre VM du groupe) ; groupe `web` (80/443) sur la passerelle seulement.
- Déploiement : fusion sur `main` de `kinetix-backend` → image `ghcr.io/insa-sdbd-kinetix/kinetix-api` ; fusion sur `main` de `kinetix-infra` → le runner de la passerelle fait `docker compose pull && up -d` et vérifie `/api/health`.
- GPU pour l'entraînement : serveurs INSA `srv-gei-gpu1` (2 cartes ~20 Go) et `srv-gei-gpu2`, via le réseau INSA ou le VPN, lancer les entraînements dans `tmux`.

## Sources à lire en direct

- Jira : site `insa-toulouse-team-xdtk1v8g.atlassian.net`, projet SCRUM, tableau 1, cloudId `6d66d9b8-6c2d-4470-88d8-d951d954650c`.
- Confluence : espace SVAAT. Dossiers : 1 · Pilotage du projet, 2 · Produit et besoins, 3 · Données et vision, 4 · Architecture et DevOps, 5 · Éco-conception et conformité, Remise individuelle. Page « Réserve d'idées » pour les anciens tickets.
- GitHub : cloner les dépôts publics en lecture pour lire `git log`, les branches et les fichiers.
