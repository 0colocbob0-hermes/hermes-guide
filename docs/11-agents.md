---
title: "AGENTS SPÉCIALISÉS"
---

# AGENTS SPÉCIALISÉS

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