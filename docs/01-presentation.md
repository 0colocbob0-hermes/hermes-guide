---
title: "PRÉSENTATION DE HERMES"
---

# PRÉSENTATION DE HERMES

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

!!! success "Résumé du Chapitre 1"

- **Hermes** est un agent IA autonome, pas un simple chatbot
- Il utilise une **boucle agentique** : perception → raisonnement → action → rétroaction
- Les **tools** sont les mains qui exécutent
- Les **skills** sont les procédures apprises
- **MCP** connecte Hermes à des services externes
- La **mémoire** persiste entre les sessions

---