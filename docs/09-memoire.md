---
title: "MÉMOIRE ET CONTEXTE"
---

# MÉMOIRE ET CONTEXTE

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

!!! success "Résumé du Chapitre 9"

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