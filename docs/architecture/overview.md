# Architecture

Monolithe modulaire : une application Angular, une API FastAPI, une base PostgreSQL.

## Implémenté (phase 1)

```mermaid
flowchart LR
    B[Navigateur] --> N[nginx + Angular]
    N -->|/api et /health| R[Routes FastAPI]
    R --> S[HealthService]
    S --> Rep[SystemRepository]
    Rep --> DB[(PostgreSQL + pgvector)]
    Mig[Job migrate : Alembic] --> DB
```

Séquence de démarrage Compose : `db` (healthy) → `migrate` (terminé avec succès) → `backend` (ready) → `frontend`.

## Cible (non implémentée)

```mermaid
flowchart TB
    UI[Angular] --> API[FastAPI /api/v1]
    subgraph Services
      ING[Ingestion] --- ANA[Analytics]
      CV[CV parsing] --- MAT[Matching]
      RAG[RAG] --- AG[Agent LangGraph]
    end
    API --> Services
    Services --> DB[(PostgreSQL + pgvector)]
    MAT --> EMB[Modèle d'embeddings local]
    RAG --> OLL[Ollama]
    AG --> OLL
    AF[Airflow, optionnel] --> ING
```

## Couches du backend

| Dossier | Rôle | Règle |
|---|---|---|
| `app/api` | HTTP : routes, dépendances | Aucune logique métier |
| `app/services` | Logique métier | Indépendante de HTTP |
| `app/repositories` | Accès aux données | Seul endroit contenant des requêtes |
| `app/schemas` | Contrats Pydantic | Pas d'objet ORM exposé |
| `app/models` | Modèles ORM | Tables à partir de la phase 2 |
| `app/core` | Configuration, logs, erreurs, base | Transverse |

Les modules `pipelines`, `analytics`, `cv_parser`, `matching`, `rag`, `agents` et `evaluation` seront ajoutés par leur phase.

## Contrats transverses

- Erreurs : `{"error": {"code", "message", "request_id", "details?"}}`.
- Corrélation : en-tête `X-Request-ID`, repris dans chaque ligne de log.
- Santé : `/health/live` (processus), `/health/ready` (503 si dépendance inutilisable), `/api/v1/system/status` (pour l'interface).

## Base de données

Aucune table métier pour l'instant : la migration `0001` active seulement `vector`. Le schéma et son diagramme ERD seront produits en phase 2.
