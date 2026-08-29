---
title: "GIT ET SAUVEGARDE"
---

# GIT ET SAUVEGARDE

## 13.1 Maintenir Hermes avec Git

### Dépôt upstream vs personnel

```
┌─────────────────────────────────────────────────────────┐
│  GitHub/NousResearch/hermes-agent                      │
│  (Upstream officiel — tu ne modifies pas)               │
└─────────────────────────────────────────────────────────┘
                         │
                         │ fork
                         ▼
┌─────────────────────────────────────────────────────────┐
│  GitHub/ton-pseudo/hermes-agent                        │
│  (Ton fork — pour contributions ou personnalisation)    │
└─────────────────────────────────────────────────────────┘
```

### Structure de branches recommandée

```
main          ← Toujours stable, synchronisé avec upstream
│
├── feature/   ← Nouvelles fonctionnalités
│   ├── feature/mcp-custom
│   └── feature/new-skill
│
├── fix/       ← Corrections de bugs
│   └── fix/tool-timeout
│
└── config/    ← Ta configuration personnelle
    └── config/perso
```

## 13.2 Configuration Git

### Initialisation

```bash
# Dans HERMES_HOME
cd ~/.hermes

# Initialiser Git (si pas déjà fait)
git init

# Ajouter upstream
git remote add upstream https://github.com/NousResearch/hermes-agent.git

# Vérifier
git remote -v
```

### .gitignore recommandé

```bash
# ~/.hermes/.gitignore

# Secrets
.env
**/*.key
**/*.pem
**/tokens/

# Données sensibles
sessions/
memory/user_profile.db
memory/summaries/

# Logs
logs/
*.log

# Backup
backup/

# Gateway tokens
gateway/

# Build artifacts
__pycache__/
*.pyc
.pytest_cache/
.coverage
htmlcov/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Config locale (optionnel — à versionner si partagée)
# config.yaml
```

## 13.3 Stratégie de commits

### Messages de commit conventionnels

```bash
# Configuration
git commit -m "config: activer MCP GitHub"
git commit -m "config: augmenter timeout shell à 120s"

# Skills
git commit -m "skill: ajouter k8s-deploy v1.0"
git commit -m "skill(k8s): améliorer gestion des erreurs"

# Outils
git commit -m "tools: configurer approval dangerous"

# Documentation
git commit -m "docs: ajouter guide d'installation"

# Fix
git commit -m "fix: corriger timeout MCP postgres"
```

### Fréquence des commits

| Type de changement     | Fréquence                      |
| ---------------------- | ------------------------------ |
| Config majeure         | Après chaque changement validé |
| Skill nouveau/modified | Après test réussi              |
| Documentation          | Régulièrement (hebdo)          |
| Backup                 | Automatique (hermes backup)    |

## 13.4 Sauvegardes

### Sauvegarde Hermes native

```bash
# Sauvegarde complète (inclut secrets)
hermes backup

# Résultat : ~/.hermes/backup/hermes-backup-YYYY-MM-DD.tar.gz
```

**Contenu de la sauvegarde :**

- ✅ `.env` (secrets)
- ✅ `config.yaml`
- ✅ `SOUL.md`
- ✅ `sessions/`
- ✅ `memory/`
- ✅ `cron/jobs.db`
- ✅ `gateway/`

### Sauvegarde externe

```bash
# Copie vers un drive externe
cp ~/.hermes/backup/*.tar.gz /mnt/backup-drive/hermes/

# Copie vers cloud (ex: rclone vers S3)
rclone cp ~/.hermes/backup/ remote:hermes-backups/

# Chiffrement avant envoi cloud
gpg --cipher-algo AES256 --symmetric hermes-backup-*.tar.gz
```

### Automatisation des sauvegardes

```yaml
# ~/.hermes/cron/jobs/
sauvegarde-auto:
  schedule: "0 3 * * *" # 3h du matin
  prompt: |
    1. Exécuter hermes backup
    2. Copier vers /mnt/backup-drive/hermes/
    3. Nettoie les backups de > 30 jours
    4. Vérifie l'intégrité (checksum)
```

## 13.5 Restauration

### Restauration native

```bash
# Lister les backups disponibles
hermes import --list

# Restaurer un backup
hermes import ~/.hermes/backup/hermes-backup-2026-08-29.tar.gz
```

### Restauration manuelle

```bash
# Arrêter Hermes
hermes gateway stop  # Si actif

# Extraire
cd ~
tar -xzf hermes-backup-2026-08-29.tar.gz

# Vérifier
ls -la ~/.hermes/

# Redémarrer
hermes
```

### Restauration partielle

```bash
# Restaurer uniquement la config
tar -xzf hermes-backup-*.tar.gz -C ~/.hermes/ config.yaml SOUL.md

# Restaurer uniquement les skills
tar -xzf hermes-backup-*.tar.gz -C ~/.hermes/ memory/skills_learned/
```

## 13.6 Stratégie recommandée

### Quotidienne

- ✅ `hermes backup` automatique à 3h du matin
- ✅ Copie locale vers un autre disque

### Hebdomadaire

- ✅ Commit Git de la configuration
- ✅ Copie cloud chiffrée
- ✅ Test de restauration (sur une VM ou container)

### Mensuelle

- ✅ Nettoyage des vieux backups (> 90 jours)
- ✅ Vérification des checksums
- ✅ Mise à jour de la documentation

---

!!! success "Résumé du Chapitre 13"

**Git :**

- Upstream : `NousResearch/hermes-agent`
- Ton fork : pour personnalisation
- Branches : `main`, `feature/*`, `fix/*`, `config/*`

**.gitignore essentiel :**

- `.env` (secrets)
- `sessions/`, `memory/` (données perso)
- `logs/`, `backup/` (générés)

**Sauvegarde :**

- `hermes backup` — Native complète
- Copie externe — Drive/cloud
- Automatique — Via cron

**Restauration :**

- `hermes import` — Native
- `tar -xzf` — Manuelle

---