# ADR-0002 — SQLAlchemy synchrone avec psycopg 3

Statut : accepté (2026-11-27).

**Contexte.** Charge mono-utilisateur ; les pipelines et le calcul ML sont synchrones.
**Décision.** Moteur synchrone ; FastAPI exécute les routes `def` dans un pool de threads.
**Conséquences.** Moins de complexité. L'asynchrone sera réservé aux flux qui le justifient (streaming du LLM).
