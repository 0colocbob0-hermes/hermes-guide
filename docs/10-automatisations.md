---
title: "AUTOMATISATIONS"
---

# AUTOMATISATIONS

## 10.1 Transformer Hermes en assistant autonome

Hermes peut exécuter des tâches **automatiquement** via le système **cron** intégré.

## 10.2 Exemples d'automatisations

### 📊 Surveillance

**Objectif :** Surveiller un service et notifier en cas de problème.

```yaml
# ~/.hermes/cron/jobs/
surveillance-api:
  schedule: "*/5 * * * *" # Toutes les 5 minutes
  prompt: |
    Vérifie si l'API https://api.monsite.com/health est opérationnelle.
    Si le statut n'est pas 200, envoie une notification Telegram.
  notify:
    - telegram
```

**Architecture :**

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Cron      │────▶│    Hermes    │────▶│  Notification│
│  (5 min)    │     │  (Healthcheck)│    │  (Telegram)  │
└─────────────┘     └──────────────┘     └─────────────┘
```

---

### 📑 Rapports périodiques

**Objectif :** Générer un rapport hebdomadaire.

```yaml
rapport-hebdo:
  schedule: "0 9 * * 1" # Lundi 9h
  prompt: |
    1. Liste les commits Git de la semaine
    2. Résume les PRs mergées
    3. Liste les issues fermées
    4. Génère un rapport Markdown
    5. Envoie par email à user@example.com
  output:
    file: ~/Documents/rapport-hebdo.md
    email: user@example.com
```

---

### 💾 Sauvegardes

**Objectif :** Sauvegarder automatiquement.

```yaml
sauvegarde-quotidienne:
  schedule: "0 2 * * *" # 2h du matin
  prompt: |
    1. Crée une archive de ~/Projects
    2. Copie sur le drive externe /mnt/backup
    3. Vérifie l'intégrité
    4. Nettoie les archives de plus de 30 jours
  notify:
    - telegram (seulement en cas d'erreur)
```

---

### 📰 Résumé d'actualité

**Objectif :** Recevoir les nouvelles chaque matin.

```yaml
news-matin:
  schedule: "30 7 * * *" # 7h30 tous les jours
  prompt: |
    1. Recherche les dernières nouvelles tech sur :
       - IA
       - Open Source
       - Cybersécurité
    2. Résume en 10 points
    3. Inclus les liens
    4. Envoie sur Telegram
  notify:
    - telegram
```

---

### 📁 Traitement de fichiers

**Objectif :** Organiser les téléchargements.

```yaml
organiser-downloads:
  schedule: "0 18 * * *" # 18h tous les jours
  prompt: |
    1. Liste ~/Downloads
    2. Déplace :
       - .pdf → ~/Documents/PDFs
       - .jpg, .png → ~/Pictures
       - .zip → ~/Archives
    3. Supprime les fichiers temporaires
    4. Reporte les fichiers inconnus
```

---

### 📈 Analyse de données

**Objectif :** Analyser les ventes quotidiennes.

```yaml
analyse-ventes:
  schedule: "0 8 * * *" # 8h tous les jours
  prompt: |
    1. Connecte-toi à la base PostgreSQL
    2. Requête : ventes des dernières 24h
    3. Calcule :
       - Total ventes
       - Produit le plus vendu
       - Revenu moyen
    4. Génère un graphique
    5. Envoie le rapport
  output:
    file: ~/Documents/ventes-quotidien.md
    graph: ~/Documents/ventes-graph.png
```

---

### 🔔 Notifications

**Objectif :**Notifier en cas d'événement.

```yaml
surveillance-prix:
  schedule: "0 */2 * * *" # Toutes les 2 heures
  prompt: |
    1. Vérifie le prix de BTC/USD sur Coinbase
    2. Si le prix < 50000 OU > 60000
    3. Envoie une notification Telegram avec le prix
```

---

### 💼 Automatisation professionnelle

**Objectif :** Synchroniser des données CRM.

```yaml
sync-crm:
  schedule: "0 */4 * * *" # Toutes les 4 heures
  prompt: |
    1. Récupère les nouveaux leads depuis l'API HubSpot
    2. Valide les données
    3. Insère dans la base PostgreSQL
    4. Envoie un email de bienvenue aux nouveaux leads
    5. Loggue dans ~/Logs/crm-sync.log
```

---

## 10.3 Configuration des automatisations

### Commandes cron

```bash
# Créer un job
hermes cron create "rapport-hebdo"

# Lister les jobs
hermes cron list

# Voir un job
hermes cron show rapport-hebdo

# Modifier un job
hermes cron edit rapport-hebdo

# Supprimer un job
hermes cron delete rapport-hebdo

# Activer/désactiver
hermes cron enable rapport-hebdo
hermes cron disable rapport-hebdo

# Voir les logs
hermes cron logs rapport-hebdo

# Tester un job (exécution immédiate)
hermes cron run rapport-hebdo
```

### Format cron

```
┌───────────── minute (0-59)
│ ┌───────────── heure (0-23)
│ │ ┌───────────── jour du mois (1-31)
│ │ │ ┌───────────── mois (1-12)
│ │ │ │ ┌───────────── jour de la semaine (0-6, 0=dimanche)
│ │ │ │ │
│ │ │ │ │
* * * * *
```

**Exemples :**

| Expression    | Signification               |
| ------------- | --------------------------- |
| `*/5 * * * *` | Toutes les 5 minutes        |
| `0 * * * *`   | Toutes les heures à :00     |
| `0 9 * * *`   | Tous les jours à 9h         |
| `0 9 * * 1-5` | Jours ouvrables à 9h        |
| `0 0 * * 0`   | Tous les dimanches à minuit |
| `30 14 1 * *` | 1er du mois à 14h30         |

---

## 10.4 Architecture recommandée

### Pour chaque type d'automatisation

#### Surveillance

```yaml
architecture:
  - cron: "*/5 * * * *"
  - hermes: healthcheck
  - tool: web_fetch ou execute_command
  - condition: if status != 200
  - action: notify (telegram/discord)
```

#### Rapports

```yaml
architecture:
  - cron: "0 9 * * 1"
  - hermes: collecte + analyse + rédaction
  - tools: git, github, jira (via MCP)
  - output: fichier Markdown + email
```

#### Traitement de fichiers

```yaml
architecture:
  - cron: "0 18 * * *"
  - hermes: classification + déplacement
  - tools: files (read, write, move)
  - logging: fichier de log
```

---

!!! success "Résumé du Chapitre 10"

**Automatisations possibles :**

- Surveillance de services
- Rapports périodiques
- Sauvegardes
- Résumé d'actualité
- Traitement de fichiers
- Analyse de données
- Notifications
- Synchronisation

**Commandes cron :**

- `hermes cron create` — Créer
- `hermes cron list` — Lister
- `hermes cron run` — Tester

**Format cron :**

```
* * * * *
│ │ │ │ │
│ │ │ │ └─ Jour semaine (0-6)
│ │ │ └─── Mois (1-12)
│ │ └───── Jour du mois (1-31)
│ └─────── Heure (0-23)
└───────── Minute (0-59)
```

---