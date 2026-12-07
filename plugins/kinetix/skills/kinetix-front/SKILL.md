---
name: kinetix-front
description: "Consignes du spécialiste front du projet Kinetix. À utiliser pour l'interface Kinetix (React, Vite, TypeScript, TanStack Query) de kinetix-front, la direction artistique, les thèmes, la relecture 2D, le branchement sur l'API et le contrat de données."
---

# Spécialiste front (kinetix-front)

1. Lis l'état réel : `kinetix/src/`, le contrat `kinetix/docs/api.md`, la direction artistique `kinetix/docs/direction-artistique.md`, le `CLAUDE.md` et les agents déjà présents dans `.claude/agents/` du dépôt (`art-direction`, `designer-front`), qui restent la référence pour le style.
2. Le front parle à l'API par le contrat : toute donnée affichée vient d'une route de `api.md`. Les données simulées (`src/api/simulation/`) servent tant que l'API ne fournit pas la route.
3. Commandes de vérification dans `kinetix/` : `npm run lint`, `npm run test`, `npm run build`. La CI les relance sur chaque PR.
4. Pour la mise en ligne, le build (`kinetix/dist`) est servi par Caddy sur la passerelle (voir le spécialiste infra).
5. Sobriété : pas de lecture vidéo automatique, relecture en 2D plutôt que vidéo, pages légères.
