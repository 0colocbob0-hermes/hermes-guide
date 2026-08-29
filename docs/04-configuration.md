---
title: "CONFIGURATION"
---

# CONFIGURATION

## 4.1 Fichier de configuration principal

Le fichier `config.yaml` dans `~/.hermes/` est le cœur de ta configuration.

### Structure complète

```yaml
# ═══════════════════════════════════════════════════════════
# CONFIGURATION HERMES AGENT
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# SECTION 1 : MODÈLE IA
# ───────────────────────────────────────────────────────────
model:
  # Fournisseur principal
  provider: nous # nous, openai, anthropic, openrouter, ollama, etc.
  name: nous-hermes-3 # Nom du modèle

  # Fournisseur de fallback (optionnel)
  fallback:
    provider: openrouter
    name: anthropic/claude-3-haiku

  # Paramètres de génération
  temperature: 0.7 # Créativité (0 = déterministe, 1 = créatif)
  max_tokens: 4096 # Limite de tokens en sortie
  timeout: 60 # Timeout en secondes

# ───────────────────────────────────────────────────────────
# SECTION 2 : OUTILS (TOOLS)
# ───────────────────────────────────────────────────────────
tools:
  # Exécution de commandes shell
  shell:
    enabled: true
    approval: "dangerous" # none, dangerous, all
    backend: local # local, docker, ssh

  # Navigation web
  browser:
    enabled: true
    backend: playwright # playwright, puppeteer, http

  # Recherche web
  search:
    enabled: true
    engine: google # google, bing, duckduckgo

  # Manipulation de fichiers
  files:
    enabled: true
    allowed_paths: # Restriction des chemins accessibles
      - ~/Documents
      - ~/Projects

  # Exécution de code
  code:
    enabled: true
    language: python # python, node, bash
    sandbox: true # Isolation

# ───────────────────────────────────────────────────────────
# SECTION 3 : MCP (MODEL CONTEXT PROTOCOL)
# ───────────────────────────────────────────────────────────
mcp_servers:
  # Exemple : Serveur GitHub
  github:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-github"
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"

  # Exemple : Serveur FileSystem
  filesystem:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-filesystem"
      - "/home/user/Documents"

  # Exemple : Serveur PostgreSQL
  postgres:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-postgres"
    env:
      DATABASE_URL: "${DATABASE_URL}"

# ───────────────────────────────────────────────────────────
# SECTION 4 : MÉMOIRE
# ───────────────────────────────────────────────────────────
memory:
  enabled: true
  max_sessions: 100 # Nombre max de sessions conservées
  auto_summarize: true # Résumer automatiquement les sessions longues
  fts5_index: true # Indexation plein texte pour la recherche

# ───────────────────────────────────────────────────────────
# SECTION 5 : AUTOMATISATIONS (CRON)
# ───────────────────────────────────────────────────────────
cron:
  enabled: true
  timezone: "Europe/Paris"
  max_jobs: 50

# ───────────────────────────────────────────────────────────
# SECTION 6 : GATEWAY (MESSAGERIE)
# ───────────────────────────────────────────────────────────
gateway:
  enabled: false
  platforms:
    telegram:
      enabled: false
      bot_token: "${TELEGRAM_BOT_TOKEN}"
    discord:
      enabled: false
      bot_token: "${DISCORD_BOT_TOKEN}"
    slack:
      enabled: false
      bot_token: "${SLACK_BOT_TOKEN}"

# ───────────────────────────────────────────────────────────
# SECTION 7 : LOGS
# ───────────────────────────────────────────────────────────
logging:
  level: info # debug, info, warning, error
  file: ~/.hermes/logs/hermes.log
  max_size: 10MB
  retention: 7 # Jours de conservation
```

## 4.2 Paramètres détaillés

### SECTION 1 : MODÈLE IA

| Paramètre           | Rôle                   | Valeur typique                                        | Conséquences si mal configuré                | Exemple                |
| ------------------- | ---------------------- | ----------------------------------------------------- | -------------------------------------------- | ---------------------- |
| `provider`          | Fournisseur du modèle  | `nous`, `openai`, `anthropic`, `openrouter`, `ollama` | Hermes ne peut pas se connecter              | `provider: nous`       |
| `name`              | Nom du modèle          | Dépend du fournisseur                                 | Modèle incorrect ou inexistant               | `name: nous-hermes-3`  |
| `fallback.provider` | Fournisseur de secours | Idem provider                                         | Pas de repli en cas d'erreur                 | `provider: openrouter` |
| `temperature`       | Créativité             | `0.3` à `0.9`                                         | Trop bas = robotique, trop haut = incohérent | `0.7`                  |
| `max_tokens`        | Limite de sortie       | `2048` à `8192`                                       | Réponses tronquées si trop bas               | `4096`                 |
| `timeout`           | Délai d'attente        | `30` à `120`                                          | Timeout fréquents si trop bas                | `60`                   |

---

### SECTION 2 : OUTILS

#### Tool : Shell

| Paramètre  | Rôle                 | Valeur typique             | Conséquences               | Exemple     |
| ---------- | -------------------- | -------------------------- | -------------------------- | ----------- |
| `enabled`  | Activer/désactiver   | `true`/`false`             | Tool indisponible si false | `true`      |
| `approval` | Niveau d'approbation | `none`, `dangerous`, `all` | Sécurité vs commodité      | `dangerous` |
| `backend`  | Où exécuter          | `local`, `docker`, `ssh`   | Isolation différente       | `local`     |

**Niveaux d'approbation :**

- `none` : Aucune approbation requise (⚠️ risqué)
- `dangerous` : Approbation pour les commandes dangereuses (✅ recommandé)
- `all` : Approbation pour toute commande (🐌 lent mais sûr)

#### Tool : Browser

| Paramètre | Rôle                 | Valeur typique                    | Conséquences                   | Exemple      |
| --------- | -------------------- | --------------------------------- | ------------------------------ | ------------ |
| `enabled` | Activer/désactiver   | `true`/`false`                    | Navigation impossible si false | `true`       |
| `backend` | Moteur de navigation | `playwright`, `puppeteer`, `http` | Capabilities différentes       | `playwright` |

#### Tool : Files

| Paramètre       | Rôle               | Valeur typique   | Conséquences                     | Exemple           |
| --------------- | ------------------ | ---------------- | -------------------------------- | ----------------- |
| `enabled`       | Activer/désactiver | `true`/`false`   | Manipulation fichiers impossible | `true`            |
| `allowed_paths` | Chemins autorisés  | Liste de chemins | Accès refusé hors chemins        | `["~/Documents"]` |

---

### SECTION 3 : MCP

| Paramètre | Rôle                            | Valeur typique          | Conséquences            | Exemple               |
| --------- | ------------------------------- | ----------------------- | ----------------------- | --------------------- |
| `command` | Commande pour lancer le serveur | `npx`, `node`, `python` | Serveur ne démarre pas  | `npx`                 |
| `args`    | Arguments à passer              | Tableau                 | Mauvaise configuration  | `["-y", "package"]`   |
| `env`     | Variables d'environnement       | Objet                   | Authentification échoue | `{ TOKEN: "${VAR}" }` |

---

### SECTION 4 : MÉMOIRE

| Paramètre        | Rôle                | Valeur typique | Conséquences                | Exemple |
| ---------------- | ------------------- | -------------- | --------------------------- | ------- |
| `enabled`        | Activer la mémoire  | `true`/`false` | Pas de persistance si false | `true`  |
| `max_sessions`   | Sessions conservées | `50` à `200`   | Disque plein si trop haut   | `100`   |
| `auto_summarize` | Résumé auto         | `true`/`false` | Contexte perdu si false     | `true`  |

---

## 4.3 Configuration minimale

Pour démarrer rapidement :

```yaml
# ~/.hermes/config.yaml — MINIMAL
model:
  provider: nous
  name: nous-hermes-3

tools:
  shell:
    enabled: true
    approval: dangerous
  files:
    enabled: true

memory:
  enabled: true
```

---

## 4.4 Configuration avancée

Pour une utilisation professionnelle :

```yaml
# ~/.hermes/config.yaml — AVANCÉE
model:
  provider: openrouter
  name: anthropic/claude-3-5-sonnet
  fallback:
    provider: openrouter
    name: openai/gpt-4o-mini
  temperature: 0.5
  max_tokens: 8192
  timeout: 120

tools:
  shell:
    enabled: true
    approval: dangerous
    backend: docker
  browser:
    enabled: true
    backend: playwright
  search:
    enabled: true
    engine: google
  files:
    enabled: true
    allowed_paths:
      - ~/Projects
      - ~/Documents/Work
  code:
    enabled: true
    language: python
    sandbox: true

mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"
  filesystem:
    command: npx
    args:
      ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/Projects"]

memory:
  enabled: true
  max_sessions: 200
  auto_summarize: true
  fts5_index: true

cron:
  enabled: true
  timezone: "Europe/Paris"
  max_jobs: 50

logging:
  level: debug
  max_size: 50MB
  retention: 30
```

---

## 4.5 Commandes de configuration

```bash
# Voir la configuration actuelle
hermes config get

# Voir une valeur spécifique
hermes config get model.provider

# Définir une valeur
hermes config set model.provider openrouter

# Définir une valeur imbriquée
hermes config set tools.shell.approval all

# Vérifier la configuration
hermes config check

# Migrer la configuration (après mise à jour)
hermes config migrate

# Réinitialiser aux valeurs par défaut
hermes config reset
```

---

!!! success "Résumé du Chapitre 4"

**Fichier principal :** `~/.hermes/config.yaml`

**Sections clés :**

1. **model** — Fournisseur et paramètres IA
2. **tools** — Configuration des outils
3. **mcp_servers** — Serveurs MCP
4. **memory** — Gestion de la mémoire
5. **cron** — Automatisations
6. **gateway** — Messagerie
7. **logging** — Journaux

**Commandes :**

- `hermes config get` — Lire la config
- `hermes config set` — Modifier la config
- `hermes config check` — Vérifier
- `hermes config migrate` — Migrer après mise à jour

---