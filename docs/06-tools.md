---
title: "TOOLS"
---

# TOOLS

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

!!! success "Résumé du Chapitre 6"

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