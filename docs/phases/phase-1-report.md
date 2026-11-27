# Phase 1 — Rapport de fondation

Date : 27 novembre 2026. **Statut : partiellement validée.** Le code est vérifié ; Docker Compose et la CI ne le sont pas.

## Réalisé

- Backend FastAPI : configuration Pydantic, logs JSON, identifiants de requête, erreurs uniformes, endpoints de santé.
- PostgreSQL + pgvector, SQLAlchemy, migration Alembic `0001`.
- Angular 22 : page d'état connectée à l'API, intercepteur d'erreurs, thèmes sombre et clair.
- Dockerfiles, Compose, nginx, GitHub Actions, Makefile, script d'audit matériel, documentation.

## Critères d'acceptation

| Critère | Statut | Preuve |
|---|---|---|
| Les services démarrent via `docker compose up` | **Non vérifié** | Téléchargement des images refusé ; seul `docker compose config` a réussi |
| Endpoint de santé du backend | Vérifié | Tests et appels HTTP |
| Connexion à la base | Vérifié | PostgreSQL 16.15 natif, panne et reprise testées |
| Angular communique avec le backend | Vérifié | Test Playwright via nginx |
| Migrations | Vérifié | upgrade, downgrade, upgrade ; commande `alembic` |
| Tests | Vérifié | Voir ci-dessous |
| La CI exécute lint et tests | **Non vérifié** | Workflow validé par actionlint, jamais exécuté (pas de dépôt distant) |

## Résultats mesurés (depuis un clone vierge)

| Contrôle | Résultat |
|---|---|
| ruff (lint, format), mypy strict | Aucune erreur |
| pytest | 21 réussis (16 unitaires, 5 d'intégration), couverture lignes et branches 96 % |
| ESLint, Prettier | Aucune erreur |
| Vitest | 8 réussis |
| Build Angular | 268 kB initiaux (75 kB transférés, estimation Angular) |
| Playwright | 1 réussi |
| `npm audit`, `pip-audit` | Aucune vulnérabilité connue signalée à cette date |

Mesure ponctuelle, hors clone : `/api/v1/system/status`, 200 requêtes séquentielles, p50 3,9 ms et p95 5,3 ms (2 vCPU, base locale, sans nginx). Ce n'est pas un test de charge.

Vérifié aussi manuellement par script : base arrêtée → « Degraded » puis reprise sans redémarrer l'API ; API arrêtée → message d'erreur ; thème mémorisé ; lien d'évitement ; aucune erreur console sous la CSP ; pas de débordement à 360 px.

## Problèmes trouvés et corrigés

1. `alembic upgrade head` ne trouvait pas le package `app` dans la disposition du conteneur : le service `migrate` aurait échoué. Corrigé et couvert par un test.
2. Le client de test Starlette signalait `httpx` comme déprécié : remplacé par `httpx2`.
3. 7 alertes npm modérées sur l'outillage de lint : `typescript-eslint` mis à jour.
4. L'optimisation CSS d'Angular était incompatible avec la CSP prévue : désactivée.

## Reste à faire

1. Exécuter `docker compose up -d --build` puis `npm run e2e` sur ta machine.
2. Pousser sur GitHub et obtenir une CI verte.
3. Exécuter `python scripts/check_hardware.py`.
4. Choisir une licence avant publication.

## Étape suivante

Phase 2 (plan dans la [roadmap](../roadmap.md)), après validation des points 1 et 2.
