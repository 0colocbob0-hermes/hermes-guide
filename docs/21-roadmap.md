---
title: "ROADMAP D'APPRENTISSAGE"
---

# ROADMAP D'APPRENTISSAGE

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

!!! success "Résumé du Chapitre 21"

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