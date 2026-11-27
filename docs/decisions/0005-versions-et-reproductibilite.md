# ADR-0005 — Versions et reproductibilité

Statut : accepté (2026-11-27).

**Décision.** Python 3.12, Angular 22, Node 22. Dépendances Python verrouillées par `uv pip compile` (`requirements*.lock`), npm par `package-lock.json`.
**Mise à jour des verrous** (depuis `backend/`) :

    uv pip compile pyproject.toml --universal --python-version 3.12 -o requirements.lock
    uv pip compile pyproject.toml --extra dev --universal --python-version 3.12 -o requirements-dev.lock

**Limites.** Les verrous Python n'incluent pas d'empreintes ; les images Docker ne sont pas épinglées par digest.
