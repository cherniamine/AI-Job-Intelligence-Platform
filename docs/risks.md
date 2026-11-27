# Registre des risques

| # | Risque | Impact | Parade | Phase |
|---|---|---|---|---|
| R1 | Docker Compose jamais exécuté (images bloquées dans l'environnement de construction) | Élevé | Lancer `docker compose up -d --build` en local ou le job CI `stack` | 1 |
| R2 | Matériel utilisateur inconnu | Élevé | `scripts/check_hardware.py` ; modèle configurable | 5–7 |
| R3 | Modèles non téléchargeables dans l'environnement de construction | Élevé | Benchmarks et évaluations exécutés sur ta machine, ou réseau autorisé | 5–7 |
| R4 | Peu de données d'emploi réutilisables légalement, notamment pour la Tunisie (non encore vérifié) | Élevé | Vérifier les conditions de chaque source ; import CSV/JSON ; démo étiquetée | 2 |
| R5 | Annotation de 20 000 paires irréaliste | Élevé | Pooling : ~30 profils, union des meilleurs résultats de chaque méthode (~40 offres), soit ~1 200 jugements ≈ 10 h à 30 s | 5 |
| R6 | Données synthétiques favorisant une méthode (même vocabulaire que la taxonomie) | Élevé | Génération indépendante, reformulations, sous-ensemble réel anonymisé, limites publiées | 5 |
| R7 | Precision@K dépend du seuil de pertinence | Moyen | Fixer le seuil (proposé : label ≥ 3) avant toute mesure | 5 |
| R8 | Jugement automatique du RAG peu fiable avec un petit modèle local | Moyen | Jeu manuel de référence pour calibrer | 6 |
| R9 | PyMuPDF est sous licence AGPL (ou commerciale) | Moyen | Préférer pdfplumber (MIT), à confirmer sur des CV tests | 4 |
| R10 | Airflow lourd pour une machine locale | Moyen | Profil Compose optionnel ; pipeline lançable sans lui | 2 |
| R11 | Dépendances ML volumineuses (PyTorch) | Moyen | Roues CPU ; image distincte si nécessaire | 5 |
| R12 | Périmètre large par rapport au planning | Élevé | Priorité : pipeline, matching évalué, RAG, agent ; le reste ensuite | toutes |
| R13 | Injection de prompt via offres ou CV | Élevé | Contenu traité comme donnée, outils en liste blanche, sorties validées, tests adverses | 6–7 |
| R14 | Écart de versions : pgvector 0.6.0 en test local, image `pgvector/pgvector:pg16` en Compose | Faible | La CI teste avec l'image Compose ; épingler les tags en phase 8 | 1, 8 |
