# ADR-0003 — PostgreSQL + pgvector comme seul stockage

Statut : accepté (2026-11-27).

**Décision.** Relationnel, recherche plein texte et vecteurs dans PostgreSQL 16 ; pas de base vectorielle séparée. Le schéma évolue uniquement par migrations Alembic, appliquées par un service dédié.
**Conséquences.** La recherche plein texte native de PostgreSQL n'est pas BM25 : la phase 5 implémentera BM25 explicitement. L'extension exige un rôle autorisé à la créer.
