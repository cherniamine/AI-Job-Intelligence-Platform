# Phase 0 — Audit du dépôt et de l'environnement

Date : 27 novembre 2026.

## 1. Dépôt

- Aucun code ni dépôt Git dans l'espace de travail : le projet est initialisé de zéro.
- Aucun dépôt existant n'a été fourni ; une recherche « job » dans les dépôts GitHub accessibles à la session n'a rien retourné.
- Rien à réutiliser ni à préserver.

## 2. Environnement de construction

Il s'agit du conteneur cloud utilisé pour développer, **pas de ta machine**.

| Élément | Constat |
|---|---|
| Système | Ubuntu 24.04, 2 vCPU, 7,8 Go RAM, pas de GPU NVIDIA détecté, ~30 Go libres |
| Python | 3.12.3 (utilisé), 3.13 présent |
| Node / npm | 22.23.5 / 10.9.9 |
| Docker | 29.9.3, Compose 5.7.1, démon démarrable |
| Images Docker | Téléchargement refusé : Docker Hub, mirror.gcr.io, ECR public, ghcr.io, quay.io |
| PostgreSQL | 16.15 natif ; pgvector 0.6.0 installé via apt |
| Ollama | Absent ; ollama.com et huggingface.co injoignables |
| Registres | PyPI, npm et apt accessibles |

Conséquences : Docker Compose ne peut pas être exécuté ici, et aucun modèle d'IA ne peut y être téléchargé.

## 3. Ta machine et le LLM local

RAM, CPU et GPU de ta machine sont inconnus. Aucun modèle n'est donc choisi.
Exécute `python scripts/check_hardware.py` et transmets le résultat avant la phase 5.
Le choix se fera ensuite par mesure (latence, mémoire, qualité en français et en anglais), le nom du modèle restant configurable.

## 4. Analyse des documents de cadrage

Le Master Prompt sert de référence (phases 0 à 8) ; le cahier des charges le complète. Points à arbitrer :

| Sujet | Constat | Décision ou proposition |
|---|---|---|
| Authentification | « Auth » apparaît dans le schéma du cahier, pas dans le Master Prompt | Pas d'authentification en v1, écoute locale (ADR-0004) |
| Structure des dossiers | Les deux documents diffèrent (`ml/`, `evaluation/`, etc.) | Structure du Master Prompt ; un dossier n'est créé que lorsqu'il contient du code |
| Benchmark matching | 100 profils × 200 offres = 20 000 paires ; à 30 s par paire, ~167 h d'annotation | Proposition : pooling (voir R5), à valider avant la phase 5 |
| Maquettes jointes | Images d'inspiration contenant des chiffres illustratifs | Aucune de ces valeurs n'est reprise |
| Redis, Prometheus, Grafana, Airflow | Utiles plus tard seulement | Ajoutés quand une phase en a besoin |

Choix de langue (réversible) : interface, code et README en anglais pour les recruteurs ; rapports de projet en français.

## 5. Livrables liés

[Architecture](../architecture/overview.md) · [Roadmap](../roadmap.md) · [Risques](../risks.md) · [Décisions](../decisions/)
