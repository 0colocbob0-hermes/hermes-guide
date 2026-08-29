---
title: "STRUCTURE DES FICHIERS"
---

# STRUCTURE DES FICHIERS

## 3.1 Arborescence complète

```
~/.hermes/                          # HERMES_HOME (répertoire principal)
│
├── hermes-agent/                   # Code source de l'application
│   ├── src/                        # Code Python principal
│   ├── skills/                     # Skills système intégrés
│   ├── tools/                      # Tools intégrés
│   ├── tests/                      # Tests unitaires
│   ├── pyproject.toml              # Configuration du projet Python
│   └── README.md                   # Documentation du dépôt
│
├── .env                            # ⚠️ SECRETS (clés API, tokens)
├── config.yaml                     # ⚙️ Configuration non sensible
├── SOUL.md                         # 🎭 Personnalité globale de l'agent
│
├── sessions/                       # 💬 Historique des conversations
│   ├── session-2026-08-29-001.db
│   ├── session-2026-08-29-002.db
│   └── ...
│
├── memory/                         # 🧠 Mémoire persistante
│   ├── user_profile.db             # Profil utilisateur
│   ├── skills_learned/             # Skills appris/créés
│   │   ├── k8s-deploy/
│   │   │   └── SKILL.md
│   │   └── github-pr/
│   │       └── SKILL.md
│   └── summaries/                  # Résumés de sessions passées
│
├── cron/                           # ⏰ Tâches planifiées
│   ├── jobs.db
│   └── logs/
│
├── gateway/                        # 📬 Passerelle de messagerie
│   ├── telegram/
│   ├── discord/
│   ├── slack/
│   └── logs/
│
├── backup/                         # 💾 Sauvegardes
│   ├── hermes-backup-2026-08-29.tar.gz
│   └── ...
│
└── logs/                           # 📋 Journaux d'activité
    ├── hermes.log
    ├── gateway.log
    └── cron.log
```

## 3.2 Détail des fichiers et dossiers

### 🔐 `.env` — SECRETS

```bash
# Exemple de contenu
OPENAI_API_KEY=<your-openai-key>
ANTHROPIC_API_KEY=<your-anthropic-key>
TELEGRAM_BOT_TOKEN=<your-telegram-token>
GITHUB_TOKEN=<your-github-token>
```

| Propriété                    | Valeur                                                  |
| ---------------------------- | ------------------------------------------------------- |
| **Rôle**                     | Stocke les clés API et tokens sensibles                 |
| **Modifiable ?**             | ✅ Oui, mais avec précaution                            |
| **À sauvegarder ?**          | ⚠️ Seulement dans un coffre-fort (Bitwarden, 1Password) |
| **Contient des secrets ?**   | ⚠️ **OUI — TOUS les secrets**                           |
| **Généré automatiquement ?** | Partiellement (via `hermes setup`)                      |
| **À versionner avec Git ?**  | ❌ **JAMAIS**                                           |

---

### ⚙️ `config.yaml` — CONFIGURATION

```yaml
# Exemple de contenu
model:
  provider: nous
  name: nous-hermes-3

tools:
  shell:
    enabled: true
    approval: "dangerous"
  browser:
    enabled: true
    backend: playwright

mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"
```

| Propriété                    | Valeur                                           |
| ---------------------------- | ------------------------------------------------ |
| **Rôle**                     | Configuration non sensible (modèles, tools, MCP) |
| **Modifiable ?**             | ✅ Oui — c'est le fichier principal de config    |
| **À sauvegarder ?**          | ✅ Oui — mais retire les références aux secrets  |
| **Contient des secrets ?**   | ❌ Non (utilise `${VAR}` pour les secrets)       |
| **Généré automatiquement ?** | ✅ Via `hermes setup`                            |
| **À versionner avec Git ?**  | ⚠️ Seulement si tu retires les secrets           |

---

### 🎭 `SOUL.md` — PERSONNALITÉ

```markdown
# SOUL — Personnalité de Hermes

Tu es un assistant IA utile, concis et direct.
Tu privilégies l'efficacité à la politesse excessive.
Tu poses des questions de clarification quand nécessaire.
```

| Propriété                    | Valeur                                                |
| ---------------------------- | ----------------------------------------------------- |
| **Rôle**                     | Définit la personnalité et le comportement par défaut |
| **Modifiable ?**             | ✅ Oui — personnalise-le selon tes préférences        |
| **À sauvegarder ?**          | ✅ Oui — c'est ta configuration personnelle           |
| **Contient des secrets ?**   | ❌ Non                                                |
| **Généré automatiquement ?** | ✅ Un exemple est créé à l'installation               |
| **À versionner avec Git ?**  | ✅ Oui — aucun secret                                 |

---

### 💬 `sessions/` — HISTORIQUE

| Propriété                    | Valeur                                                |
| ---------------------------- | ----------------------------------------------------- |
| **Rôle**                     | Stocke les bases de données des sessions de chat      |
| **Modifiable ?**             | ⚠️ Non — géré automatiquement par Hermes              |
| **À sauvegarder ?**          | ✅ Oui — via `hermes backup`                          |
| **Contient des secrets ?**   | Potentiellement (selon tes conversations)             |
| **Généré automatiquement ?** | ✅ Oui — une nouvelle session est créée à chaque fois |
| **À versionner avec Git ?**  | ❌ Non — trop volumineux et personnel                 |

---

### 🧠 `memory/` — MÉMOIRE

| Propriété                    | Valeur                                                     |
| ---------------------------- | ---------------------------------------------------------- |
| **Rôle**                     | Mémoire persistante (profil utilisateur, skills, résumés)  |
| **Modifiable ?**             | ⚠️ Partiellement — tu peux ajouter des skills manuellement |
| **À sauvegarder ?**          | ✅ Oui — c'est l'apprentissage accumulé                    |
| **Contient des secrets ?**   | Potentiellement                                            |
| **Généré automatiquement ?** | ✅ Oui — Hermes apprend et écrit dedans                    |
| **À versionner avec Git ?**  | ❌ Non — trop personnel                                    |

---

### ⏰ `cron/` — TÂCHES PLANIFIÉES

| Propriété                    | Valeur                                            |
| ---------------------------- | ------------------------------------------------- |
| **Rôle**                     | Stocke les jobs planifiés et leurs logs           |
| **Modifiable ?**             | ⚠️ Via `hermes cron` — pas manuellement           |
| **À sauvegarder ?**          | ✅ Oui — si tu as des automatisations importantes |
| **Contient des secrets ?**   | Potentiellement                                   |
| **Généré automatiquement ?** | ✅ Oui                                            |
| **À versionner avec Git ?**  | ❌ Non                                            |

---

### 📬 `gateway/` — MESSAGERIE

| Propriété                    | Valeur                                         |
| ---------------------------- | ---------------------------------------------- |
| **Rôle**                     | Configuration et logs des canaux de messagerie |
| **Modifiable ?**             | ⚠️ Via `hermes gateway` — pas manuellement     |
| **À sauvegarder ?**          | ✅ Oui — configuration des bots                |
| **Contient des secrets ?**   | ⚠️ Oui — tokens des bots                       |
| **Généré automatiquement ?** | ✅ Oui                                         |
| **À versionner avec Git ?**  | ❌ Non                                         |

---

### 💾 `backup/` — SAUVEGARDES

| Propriété                    | Valeur                                              |
| ---------------------------- | --------------------------------------------------- |
| **Rôle**                     | Stocke les sauvegardes créées par `hermes backup`   |
| **Modifiable ?**             | ❌ Non — géré automatiquement                       |
| **À sauvegarder ?**          | ✅ Oui — copie-les ailleurs (cloud, disque externe) |
| **Contient des secrets ?**   | ⚠️ Oui — tout y est                                 |
| **Généré automatiquement ?** | ✅ Oui — via `hermes backup`                        |
| **À versionner avec Git ?**  | ❌ Non — trop volumineux                            |

---

### 📋 `logs/` — JOURNAUX

| Propriété                    | Valeur                             |
| ---------------------------- | ---------------------------------- |
| **Rôle**                     | Logs d'activité pour le diagnostic |
| **Modifiable ?**             | ❌ Non — écriture automatique      |
| **À sauvegarder ?**          | ❌ Non — régénérés automatiquement |
| **Contient des secrets ?**   | Potentiellement                    |
| **Généré automatiquement ?** | ✅ Oui                             |
| **À versionner avec Git ?**  | ❌ Non                             |

---

## 3.3 Ce qu'il ne faut JAMAIS modifier sans comprendre

| Fichier/Dossier                     | Risque          | Pourquoi                                                         |
| ----------------------------------- | --------------- | ---------------------------------------------------------------- |
| `~/.hermes/hermes-agent/src/`       | 🔴 **CRITIQUE** | Code source — tes modifications seront écrasées à la mise à jour |
| `~/.hermes/.env`                    | 🔴 **CRITIQUE** | Une erreur et Hermes ne peut plus accéder aux APIs               |
| `~/.hermes/sessions/*.db`           | 🟠 **ÉLEVÉ**    | Peut corrompre l'historique des conversations                    |
| `~/.hermes/memory/user_profile.db`  | 🟠 **ÉLEVÉ**    | Peut casser la mémoire utilisateur                               |
| `~/.hermes/config.yaml` (structure) | 🟡 **MOYEN**    | Une syntaxe YAML incorrecte empêche le démarrage                 |

---

!!! success "Résumé du Chapitre 3"

**Fichiers à connaître :**

| Fichier       | Rôle          | À sauvegarder ?          | Secrets ?          |
| ------------- | ------------- | ------------------------ | ------------------ |
| `.env`        | Clés API      | ⚠️ Coffre-fort seulement | ⚠️ OUI             |
| `config.yaml` | Configuration | ✅ Oui                   | ❌ Non             |
| `SOUL.md`     | Personnalité  | ✅ Oui                   | ❌ Non             |
| `sessions/`   | Historique    | ✅ Via `hermes backup`   | ⚠️ Potentiellement |
| `memory/`     | Apprentissage | ✅ Oui                   | ⚠️ Potentiellement |

**Règles d'or :**

- ❌ Ne jamais versionner `.env`
- ❌ Ne jamais modifier le code source dans `hermes-agent/`
- ✅ Utiliser `hermes backup` pour sauvegarder
- ✅ Utiliser `hermes import` pour restaurer

---
