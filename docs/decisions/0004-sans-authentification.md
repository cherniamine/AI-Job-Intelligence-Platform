# ADR-0004 — Pas d'authentification en v1

Statut : accepté (2026-11-27), à revoir avant tout déploiement réseau.

**Décision.** Application locale mono-utilisateur ; ports publiés sur `127.0.0.1` uniquement ; même origine via nginx, donc CORS vide par défaut.
**Conséquences.** Ne pas exposer la plateforme sur un réseau : les CV seraient accessibles à tous.
