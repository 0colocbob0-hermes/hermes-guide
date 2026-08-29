---
title: "OPTIMISATION"
---

# OPTIMISATION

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

!!! success "Résumé du Chapitre 16"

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