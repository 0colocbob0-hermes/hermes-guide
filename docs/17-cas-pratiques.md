---
title: "CAS PRATIQUES"
---

# CAS PRATIQUES

## 17.1 Projet 1 — Assistant personnel simple

**Objectif :** Hermes comme assistant quotidien.

### Étape 1 : Installation

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
hermes setup --portal
```

### Étape 2 : Configuration de base

```yaml
# ~/.hermes/config.yaml
model:
  provider: nous
  name: nous-hermes-3

tools:
  shell:
    enabled: true
    approval: dangerous
  files:
    enabled: true
  web_search:
    enabled: true

memory:
  enabled: true
  auto_summarize: true
```

### Étape 3 : Personnalisation

```markdown
# ~/.hermes/SOUL.md

Tu es mon assistant personnel.

- Concis et direct
- Proactif pour suggérer des améliorations
- Mémorise mes préférences
```

### Étape 4 : Premier usage

```
hermes

> Bonjour ! Je m'appelle [ton nom].
> Mémorise que je préfère Python à JavaScript.
> Quelles sont les dernières nouvelles en IA ?
```

**Résultat :** Hermes répond et mémorise ta préférence.

---

## 17.2 Projet 2 — Agent de recherche

**Objectif :** Automatiser la veille technologique.

### Étape 1 : Configuration

```yaml
model:
  provider: openrouter
  name: openai/gpt-4o # Bon en recherche

tools:
  web_search:
    enabled: true
    engine: google
  web_fetch:
    enabled: true
  files:
    enabled: true
```

### Étape 2 : Skill de recherche

```markdown
---
name: veille-ia
description: Recherche les dernières actualités IA
trigger: /veille, veille ia, news ia
version: 1.0.0
---

# Skill: Veille IA

## Procédure

1. Recherche Google : "actualités IA [mois en cours]"
2. Fetch des 10 premiers résultats
3. Extraire : titre, date, résumé, lien
4. Filtrer : sources fiables uniquement
5. Générer rapport Markdown
6. Sauvegarder dans ~/Documents/veille-ia.md
```

### Étape 3 : Automatisation

```yaml
# ~/.hermes/cron/jobs/
veille-hebdo:
  schedule: "0 9 * * 1" # Lundi 9h
  prompt: |
    Exécute le skill veille-ia.
    Envoie le rapport par email à user@example.com.
```

---

## 17.3 Projet 3 — Agent de développement

**Objectif :** Assistant de coding.

### Étape 1 : Configuration

```yaml
model:
  provider: anthropic
  name: claude-3-5-sonnet # Excellent en code

tools:
  shell:
    enabled: true
    approval: dangerous
  files:
    enabled: true
  execute_code:
    enabled: true
    language: python
    sandbox: true
```

### Étape 2 : MCP GitHub

```yaml
mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"
```

### Étape 3 : Skills dev

```markdown
---
name: code-review
description: Review de code avec best practices
trigger: /review, review ce code, analyse ce code
---

# Skill: Code Review

## Procédure

1. Lire le code fourni
2. Vérifier :
   - Style (PEP8, ESLint, etc.)
   - Tests (couverture, pertinence)
   - Sécurité (injections, secrets)
   - Performance (complexité, N+1)
3. Lister problèmes par criticité
4. Proposer corrections
5. Générer rapport Markdown
```

---

## 17.4 Projet 4 — Surveillance automatique avec notification

**Objectif :** Monitorer un service et notifier.

### Étape 1 : Configuration Telegram

```bash
hermes gateway setup telegram
# Suivre les instructions (créer bot via @BotFather)
```

### Étape 2 : Job de surveillance

```yaml
# ~/.hermes/cron/jobs/
monitor-api:
  schedule: "*/5 * * * *"
  prompt: |
    1. Fetch https://api.monsite.com/health
    2. Si statut != 200 :
       - Notifier Telegram : "⚠️ API down"
       - Inclure erreur détaillée
    3. Si statut == 200 :
       - Logguer dans ~/logs/monitor.log
```

### Étape 3 : Test

```bash
hermes cron run monitor-api
```

---

## 17.5 Projet 5 — Hermes connecté à Telegram

**Objectif :** Interagir avec Hermes via Telegram.

### Étape 1 : Créer le bot

1. Ouvrir Telegram → @BotFather
2. `/newbot`
3. Nom : "Mon Hermes Bot"
4. Username : "mon_hermes_bot"
5. Copier le token

### Étape 2 : Configuration

```yaml
# ~/.hermes/config.yaml
gateway:
  telegram:
    enabled: true
    bot_token: "${TELEGRAM_BOT_TOKEN}"
    allowed_user_ids:
      - 123456789 # Ton user ID (obtenir via @userinfobot)
```

```bash
# Dans .env
echo "TELEGRAM_BOT_TOKEN=1234567890:AAF..." >> ~/.hermes/.env
```

### Étape 3 : Démarrer

```bash
hermes gateway start telegram
```

### Étape 4 : Tester

Envoyer sur Telegram :

```
Bonjour Hermes !
Quelle est la météo à Paris ?
```

---

## 17.6 Projet 6 — Hermes avec plusieurs modèles

**Objectif :** Router vers le modèle optimal.

### Étape 1 : Configuration OpenRouter

```yaml
model:
  provider: openrouter
  name: auto  # OpenRouter choisit

# Ou routing manuel
model:
  provider: openrouter
  routing:
    - condition: "code"
      model: anthropic/claude-3-5-sonnet
    - condition: "recherche"
      model: openai/gpt-4o
    - condition: "default"
      model: meta-llama/llama-3-70b
```

### Étape 2 : Skill de routing

```markdown
---
name: route-modele
description: Choisit le modèle optimal pour la tâche
trigger: /auto
internal: true
---

# Skill: Routing de modèle

## Matrice

| Tâche        | Modèle            |
| ------------ | ----------------- |
| Code         | Claude 3.5 Sonnet |
| Recherche    | GPT-4o            |
| Conversation | Llama 3 70B       |
| Raisonnement | o1                |
```

---

## 17.7 Projet 7 — Hermes avec MCP

**Objectif :** Connecter Hermes à GitHub et PostgreSQL.

### Étape 1 : Installer serveurs MCP

```bash
npm install -g @modelcontextprotocol/server-github
npm install -g @modelcontextprotocol/server-postgres
```

### Étape 2 : Configuration

```yaml
mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"

  postgres:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-postgres"]
    env:
      DATABASE_URL: "${DATABASE_URL}"
```

### Étape 3 : Tester

```bash
hermes mcp list
hermes mcp call github search_repos --query "hermes"
hermes mcp call postgres query --sql "SELECT * FROM users LIMIT 5"
```

---

## 17.8 Projet 8 — Architecture multi-agent

**Objectif :** Orchestration de 3 agents spécialisés.

### Étape 1 : Créer les profiles

```bash
# Agent Dev
hermes profile create dev
hermes --profile dev config set model.name claude-3-5-sonnet
hermes --profile dev skills install k8s-deploy

# Agent Research
hermes profile create research
hermes --profile research config set model.name gpt-4o
hermes --profile research skills install veille-ia

# Agent Doc
hermes profile create docs
hermes --profile docs config set model.name llama-3-70b
hermes --profile docs skills install documentation
```

### Étape 2 : Script d'orchestration

```python
#!/usr/bin/env python3
# ~/bin/hermes-orchestrator

import asyncio
import hermes

async def traiter_projet(demande):
    dev = hermes.Agent(profile="dev")
    research = hermes.Agent(profile="research")
    doc = hermes.Agent(profile="docs")

    # Parallélisation
    results = await asyncio.gather(
        dev.analyser_technique(demande),
        research.rechercher(demande),
        doc.preparer_structure(demande)
    )

    # Synthèse
    return synthesizer.fusionner(results)

# Usage
# hermes-orchestrator "Créer une API de gestion de tâches"
```

---

!!! success "Résumé du Chapitre 17"

**8 projets couverts :**

1. Assistant personnel
2. Agent de recherche
3. Agent de développement
4. Surveillance + notification
5. Telegram gateway
6. Multi-modèles
7. MCP (GitHub + PostgreSQL)
8. Multi-agent

**Chaque projet :**

- ✅ Installation étape par étape
- ✅ Configuration complète
- ✅ Test de validation

---