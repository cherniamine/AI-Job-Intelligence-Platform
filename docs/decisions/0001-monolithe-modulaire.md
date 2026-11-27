# ADR-0001 — Monolithe modulaire

Statut : accepté (2026-11-27).

**Contexte.** Un seul développeur, déploiement local.
**Décision.** Une API FastAPI découpée en couches et modules ; pas de microservices. Redis, Airflow, Prometheus et Grafana ajoutés seulement au besoin.
**Conséquences.** Démarrage et tests simples ; une extraction ultérieure reste possible tant que les services ne dépendent pas de HTTP.
