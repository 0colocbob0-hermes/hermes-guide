---
title: "PROMPTS EFFICACES"
---

# PROMPTS EFFICACES

## 12.1 Guide de rédaction de prompts

### Structure d'un bon prompt

```
┌─────────────────────────────────────────────────────────┐
│  PROMPT OPTIMAL                                         │
│                                                         │
│  1. CONTEXTE                                            │
│     "Je travaille sur un projet de..."                  │
│                                                         │
│  2. OBJECTIF                                            │
│     "Je veux accomplir..."                              │
│                                                         │
│  3. CONTRAINTES                                         │
│     "Avec les limitations suivantes..."                 │
│                                                         │
│  4. PÉRIMÈTRE                                           │
│     "Uniquement sur..."                                 │
│                                                         │
│  5. CRITÈRES D'ACCEPTATION                              │
│     "Le résultat doit..."                               │
│                                                         │
│  6. PREUVES ATTENDUES                                   │
│     "Fournis comme preuve..."                           │
└─────────────────────────────────────────────────────────┘
```

## 12.2 Comparaisons

!!! danger "Mauvais" prompt

```
"Code une API."
```

**Problèmes :**

- ❌ Pas de contexte
- ❌ Objectif flou
- ❌ Pas de contraintes
- ❌ Critères de succès inexistants
- ❌ Preuves non spécifiées

---

!!! success "Bon" prompt

```
CONTEXTE :
Je développe une application de gestion de tâches en Python avec FastAPI.

OBJECTIF :
Créer une API REST pour gérer des tâches (CRUD complet).

CONTRAINTES :
- Python 3.11+
- FastAPI
- SQLAlchemy pour la DB
- Pydantic pour la validation
- Tests avec pytest
- Couverture de tests > 80%

PÉRIMÈTRE :
- Uniquement le backend (pas de frontend)
- Endpoints : GET/POST/PUT/DELETE /tasks
- Authentification JWT (squelette uniquement)

CRITÈRES D'ACCEPTATION :
- Code fonctionnel et testé
- Documentation OpenAPI générée
- Structure de projet conforme aux bonnes pratiques
- Pas de warnings de type (mypy clean)

PREUVES ATTENDUES :
- Arborescence des fichiers
- Code des fichiers principaux
- Résultats des tests (pytest --cov)
- URL de la docs OpenAPI
```

## 12.3 Exemples par domaine

### Développement

#!!! danger "Mauvais"

```
"Fix le bug."
```

#!!! success "Bon"

```
CONTEXTE :
Application React/TypeScript. Le composant UserProfile ne se met pas à jour après modification.

OBJECTIF :
Diagnostiquer et corriger le bug de mise à jour.

CONTRAINTES :
- Ne pas casser les tests existants
- Utiliser React hooks (pas de class components)
- Conserver la signature des props

PÉRIMÈTRE :
- Fichier : src/components/UserProfile.tsx
- Uniquement le bug de mise à jour (pas de refactoring)

CRITÈRES D'ACCEPTATION :
- Le composant se met à jour après un setState
- Tests passants
- Pas de regression

PREUVES ATTENDUES :
- Explication de la cause racine
- Diff des modifications
- Résultat des tests
```

---

### Recherche

#!!! danger "Mauvais"

```
"Trouve des infos sur l'IA."
```

#!!! success "Bon"

```
CONTEXTE :
Je rédige un article sur l'état de l'IA générative en 2026.

OBJECTIF :
Rechercher les développements majeurs des 6 derniers mois.

CONTRAINTES :
- Sources fiables uniquement (papers, blogs officiels, news reconnues)
- Pas de rumeurs ou de spéculations
- Privilégier les sources primaires

PÉRIMÈTRE :
- Période : Janvier 2026 - Août 2026
- Domaines : LLMs, image generation, video generation
- Entreprises : OpenAI, Anthropic, Google, Meta, Nous Research

CRITÈRES D'ACCEPTATION :
- 10-15 développements majeurs
- Pour chaque : date, source, impact
- Organisation chronologique

PREUVES ATTENDUES :
- Tableau récapitulatif
- Liens vers les sources
- Résumé exécutif (200 mots)
```

---

### Diagnostic

#!!! danger "Mauvais"

```
"Ça marche pas."
```

#!!! success "Bon"

```
CONTEXTE :
Application Node.js qui plante en production avec "Out of memory".

OBJECTIF :
Diagnostiquer la cause de la fuite de mémoire.

CONTRAINTES :
- Accès logs uniquement (pas d'accès direct au serveur)
- Application ne peut pas être arrêtée en journée
- Environment : Docker, 2GB RAM limit

PÉRIMÈTRE :
- Logs disponibles : ~/logs/app.log (dernières 48h)
- Code : dépôt GitHub privé (accès fourni)

CRITÈRES D'ACCEPTATION :
- Cause racine identifiée avec certitude > 80%
- Preuves issues des logs
- Recommandations de fix prioritaires

PREUVES ATTENDUES :
- Analyse des logs (extraits pertinents)
- Graphique de consommation mémoire (si données disponibles)
- Liste des suspects avec niveau de confiance
- Plan de correction étape par étape
```

---

### Automatisation

#!!! danger "Mauvais"

```
"Automatise la sauvegarde."
```

#!!! success "Bon"

```
CONTEXTE :
Serveur Ubuntu 22.04 avec base PostgreSQL 15.

OBJECTIF :
Créer une automatisation de sauvegarde quotidienne.

CONTRAINTES :
- Backup chiffré (AES-256)
- Stockage : local + S3
- Rétention : 7 jours local, 30 jours S3
- Notification Telegram en cas d'échec
- Impact minimal sur les performances

PÉRIMÈTRE :
- Base : production_db (50GB)
- Chemin local : /var/backups/postgres
- Bucket S3 : mon-backup-bucket

CRITÈRES D'ACCEPTATION :
- Script bash ou job cron Hermes
- Chiffrement validé
- Tests de restauration documentés
- Logs de sauvegarde consultables

PREUVES ATTENDUES :
- Script complet
- Configuration cron
- Procédure de restauration
- Test de restauration (screenshots)
```

---

### Analyse

#!!! danger "Mauvais"

```
"Analyse ces données."
```

#!!! success "Bon"

```
CONTEXTE :
Dataset de ventes e-commerce (1 an, 100k lignes).

OBJECTIF :
Identifier les tendances et anomalies.

CONTRAINTES :
- Python avec pandas
- Visualisations avec matplotlib/seaborn
- Export des graphiques en PNG

PÉRIMÈTRE :
- Fichier : ~/data/ventes-2025.csv
- Colonnes : date, produit, catégorie, prix, quantité, client

CRITÈRES D'ACCEPTATION :
- Tendances saisonnières identifiées
- Top 10 produits par catégorie
- Anomalies détectées (> 2σ)
- Recommandations business

PREUVES ATTENDUES :
- Notebook Jupyter complet
- 5-10 visualisations clés
- Rapport Markdown (500-1000 mots)
- Dataset nettoyé
```

---

### Documentation

#!!! danger "Mauvais"

```
"Documente le projet."
```

#!!! success "Bon"

```
CONTEXTE :
Bibliothèque Python pour l'authentification OAuth2.

OBJECTIF :
Rédiger la documentation utilisateur.

CONTRAINTES :
- Format : Markdown
- Style : concis, exemples abondants
- Niveau : débutant à intermédiaire

PÉRIMÈTRE :
- README.md principal
- Guide d'installation
- Guide d'usage (5 cas courants)
- FAQ (10 questions fréquentes)

CRITÈRES D'ACCEPTATION :
- README < 100 lignes avec liens vers guides
- Installation : Linux, macOS, Windows
- Usage : 5 exemples copy-paste fonctionnels
- FAQ : questions réelles basées sur GitHub Issues

PREUVES ATTENDUES :
- Fichiers Markdown complets
- Validation des exemples (tests exécutables)
- Liens internes vérifiés
```

---

### Configuration système

#!!! danger "Mauvais"

```
"Configure le serveur."
```

#!!! success "Bon"

```
CONTEXTE :
Serveur Ubuntu 24.04 vierge, IP publique, domaine example.com.

OBJECTIF :
Configuration sécurisée pour hébergement web.

CONTRAINTES :
- HTTPS obligatoire (Let's Encrypt)
- Firewall (UFW)
- Fail2ban
- Pas de root login SSH
- Backup automatique

PÉRIMÈTRE :
- Nginx comme reverse proxy
- Docker + Docker Compose
- Applications : Nextcloud, Vaultwarden

CRITÈRES D'ACCEPTATION :
- SSL A+ sur SSL Labs
- SSH sécurisé (key-only, port non-standard)
- Firewall : seuls les ports nécessaires ouverts
- Backups : quotidiens, testés

PREUVES ATTENDUES :
- Scripts de configuration
- Output des commandes de validation
- Screenshots SSL Labs
- Procédure de restauration
```

## 12.4 Définir les éléments clés

### Objectif

**Définition :** Ce que tu veux accomplir, en une phrase claire.

**Template :**

```
OBJECTIF : [Verbe d'action] + [quoi] + [pour qui/pour quoi]
```

**Exemples :**

- ✅ "Créer une API REST pour gérer des utilisateurs"
- ✅ "Diagnostiquer le bug de performance"
- ✅ "Rechercher les meilleures pratiques CI/CD"

---

### Contexte

**Définition :** Informations background nécessaires pour comprendre la situation.

**Template :**

```
CONTEXTE :
- Projet : [description]
- Stack : [technologies]
- État actuel : [où en êtes-vous]
- Historique : [ce qui a été tenté]
```

---

### Contraintes

**Définition :** Limitations à respecter absolument.

**Types de contraintes :**

- **Techniques** : "Python 3.11+", "PostgreSQL uniquement"
- **Business** : "Budget < $100/mois", "RGPD compliant"
- **Temporelles** : "Déploiement avant vendredi"
- **Ressources** : "2GB RAM max", "1 CPU core"

---

### Périmètre

**Définition :** Délimitation de ce qui est INCLUS et EXCLUS.

**Template :**

```
PÉRIMÈTRE :
INCLUS :
- [élément 1]
- [élément 2]

EXCLUS :
- [élément 3]
- [élément 4]
```

---

### Critères d'acceptation

**Définition :** Conditions mesurables pour considérer le travail comme terminé.

**Template SMART :**

- **S**pécifique
- **M**esurable
- **A**tteignable
- **R**éaliste
- **T**emporellement défini

**Exemples :**

- ✅ "Tests passants avec couverture > 80%"
- ✅ "Temps de réponse < 200ms pour 95% des requêtes"
- ✅ "Documentation validée par 3 utilisateurs tests"

---

### Preuves attendues

**Définition :** Artifacts concrets à fournir comme preuve du travail accompli.

**Types de preuves :**

- **Code** : Fichiers, diffs, liens GitHub
- **Tests** : Output de pytest, coverage report
- **Docs** : Fichiers Markdown, URLs déployées
- **Screenshots** : UI, logs, outputs
- **Metrics** : Performance, coût, temps

---

!!! success "Résumé du Chapitre 12"

**Structure d'un bon prompt :**

1. Contexte
2. Objectif
3. Contraintes
4. Périmètre
5. Critères d'acceptation
6. Preuves attendues

**Règles d'or :**

- ✅ Être spécifique et concret
- ✅ Fournir le contexte nécessaire
- ✅ Définir des critères mesurables
- ✅ Spécifier les preuves attendues
- ❌ Éviter le flou et l'ambiguïté

---