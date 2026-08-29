---
title: "NIVEAU AVANCÉ"
---

# NIVEAU AVANCÉ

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

```mermaid
flowchart LR
    A[Extract] -->|raw_data| B[Transform]
    B -->|cleaned_data| C[Analyze]
    C -->|insights| D[Report]
    D -.->|feedback / retry| A
```

Le pipeline sépare clairement la collecte, la préparation, l’analyse et la restitution. La boucle de retour permet de relancer la collecte lorsqu’une validation échoue.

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

!!! success "Résumé du Chapitre 18"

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
