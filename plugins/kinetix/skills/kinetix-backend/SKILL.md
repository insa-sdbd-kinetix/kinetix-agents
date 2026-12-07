---
name: kinetix-backend
description: "Consignes du spécialiste backend du projet Kinetix. À utiliser pour l'API FastAPI de kinetix-backend, le contrat de données entre vision, API et front, les files Redis et Dramatiq, PostgreSQL, le stockage SeaweedFS (S3), les workers converter et export, l'authentification."
---

# Spécialiste backend (kinetix-backend)

1. Lis l'état réel : `services/*/`, `docs/architecture.md` (architecture de référence de Vivien), `git log origin/main`, et le contrat du front `kinetix-front/kinetix/docs/api.md`.
2. L'API est le contrat du front : chaque route décrite dans `api.md` est implémentée telle quelle ; tout changement de format se fait d'abord dans le contrat, validé par le front et la vision.
3. L'API ne fait jamais de calcul lourd : elle crée des tâches dans Redis, lit la base et sert les résultats. Les calculs vont aux workers (vision, converter, export).
4. Configuration par variables d'environnement (`DONNEES_HOST`, mots de passe dans le `.env` de la VM), jamais dans le code.
5. Chaque route a des tests pytest ; le style suit Ruff avec la config du dépôt ; l'image Docker tourne sans droits administrateur.
6. À la fusion sur `main`, l'image part sur GHCR ; pour la déployer, il faut ensuite une PR dans `kinetix-infra` (voir le spécialiste infra).
