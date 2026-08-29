---
title: "MCP — MODEL CONTEXT PROTOCOL"
---

# MCP — MODEL CONTEXT PROTOCOL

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

!!! success "Résumé du Chapitre 8"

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