# Sécurité

## En place

- Secrets dans `.env`, ignoré par Git ; mot de passe obligatoire, sans valeur par défaut dans le code.
- Mot de passe masqué (`SecretStr`), paramètres SQL masqués dans les logs et traces.
- Réponses d'erreur génériques ; les entrées rejetées ne sont pas renvoyées ; chaînes de requête non journalisées.
- `X-Request-ID` entrant accepté seulement s'il respecte un format strict.
- CORS fermé par défaut, joker refusé.
- Ports liés à `127.0.0.1` ; conteneur backend non root ; image nginx non privilégiée.
- En-têtes nginx : CSP, `X-Frame-Options`, `nosniff`, `Referrer-Policy`.
- `npm audit` et `pip-audit` : aucune vulnérabilité connue signalée au 2026-11-27.

## Pas encore en place

- Authentification et limitation de débit.
- Contrôle des fichiers envoyés (phase 4).
- Défenses contre l'injection de prompt (phases 6 et 7).
- Audit des dépendances automatisé en CI et analyse des images (phase 8).
- Compte de base de données à privilèges réduits : l'application utilise actuellement le superutilisateur créé par l'image.
