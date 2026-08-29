---
title: "SKILLS"
---

# SKILLS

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

!!! success "Bon"nes pratiques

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

!!! success "Résumé du Chapitre 7"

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