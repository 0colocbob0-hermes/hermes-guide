---
title: "LES MODÈLES IA"
---

# LES MODÈLES IA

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

!!! success "Résumé du Chapitre 5"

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