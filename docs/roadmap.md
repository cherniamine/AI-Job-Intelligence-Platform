# Roadmap et critères d'acceptation

Une phase n'est « validée » que si chaque critère a été vérifié par exécution. Les durées viennent du cahier des charges (estimations).

| Phase | Contenu | Durée | Critères d'acceptation | État |
|---|---|---|---|---|
| 0 Audit | Environnement, architecture, risques | — | Livrables rédigés | Terminée ; matériel utilisateur à relever |
| 1 Fondation | Angular, FastAPI, PostgreSQL, Compose, migrations, CI | 3 j | Services démarrent via Compose ; santé OK ; base vérifiée ; Angular ↔ backend ; migrations ; tests ; CI | **Partielle** : Compose et CI à exécuter |
| 2 Data engineering | Schémas, connecteurs CSV/JSON/API, validation, quarantaine, déduplication, historique des runs | 4–5 j | Import reproductible sans Internet ; relance sans doublon ; invalides gérés ; métriques disponibles | À faire |
| 3 Analytics | KPIs SQL, filtres, graphiques | 3–4 j | Données réelles du backend ; filtres ; KPIs vérifiables en SQL | À faire |
| 4 CV | PDF, extraction, profil éditable | 4 j | Champs validés ; corrigeables ; aucune compétence inventée ; fichiers temporaires supprimés | À faire |
| 5 Matching | Taxonomie, baselines, BM25, embeddings, hybride, benchmark | 4–5 j | Algorithmes comparables ; résultats reproductibles ; métriques calculées ; scores expliqués | À faire |
| 6 RAG | Retrieval hybride, LLM local, citations, évaluation | 5 j | Données réelles ; sources affichées ; refus si données insuffisantes ; jeu d'évaluation | À faire |
| 7 Agent | LangGraph, outils typés, traces, garde-fous | 4 j | Outils autorisés uniquement ; erreurs gérées ; traçable ; évaluation | À faire |
| 8 Finalisation | E2E, performance, sécurité, monitoring, démo | 4–5 j | Reproductible depuis un clone ; tests verts ; aucune faille critique ; doc conforme | À faire |

## Plan de la phase 2

1. Modèles et migration : `job_sources`, `companies`, `jobs`, `ingestion_runs`, `ingestion_errors`, avec contraintes d'unicité.
2. Interface commune des connecteurs ; CSV et JSON d'abord.
3. Validation Pydantic et quarantaine.
4. Normalisation (titres, lieux, devises, dates), `content_hash`, upsert idempotent.
5. Jeu de démonstration étiqueté « Demo » dans les données et l'interface.
6. Choix d'une source API après vérification écrite de ses conditions d'utilisation.
7. `POST /jobs/import`, historique des runs, page de suivi, explorateur d'offres minimal.
8. Tests unitaires et d'intégration, dont l'idempotence ; Airflow en dernier, en profil Compose optionnel.
