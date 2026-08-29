---
title: "COMMANDES ESSENTIELLES"
---

# COMMANDES ESSENTIELLES

## 19.1 Installation

| Commande                                                      | Fonction                  | Quand l'utiliser         |
| ------------------------------------------------------------- | ------------------------- | ------------------------ | ------------- |
| `curl -fsSL https://hermes-agent.nousresearch.com/install.sh  | bash`                     | Installation Linux/macOS | Premier setup |
| `iex (irm https://hermes-agent.nousresearch.com/install.ps1)` | Installation Windows      | Premier setup            |
| `hermes setup`                                                | Configuration interactive | Après installation       |
| `hermes setup --portal`                                       | Configuration avec OAuth  | Pour éviter les API keys |

---

## 19.2 Lancement

| Commande                        | Fonction                     | Quand l'utiliser      |
| ------------------------------- | ---------------------------- | --------------------- |
| `hermes`                        | Démarrer le chat CLI         | Usage quotidien       |
| `hermes --tui`                  | Démarrer l'interface TUI     | Pour une meilleure UX |
| `hermes gateway start`          | Démarrer la gateway          | Pour Telegram/Discord |
| `hermes gateway start telegram` | Démarrer Telegram uniquement | Usage Telegram        |

---

## 19.3 Arrêt

| Commande              | Fonction                   | Quand l'utiliser |
| --------------------- | -------------------------- | ---------------- |
| `Ctrl+C`              | Interrompre Hermes CLI     | Arrêt manuel     |
| `/stop`               | Stopper une tâche en cours | Dans le chat     |
| `hermes gateway stop` | Arrêter la gateway         | Maintenance      |

---

## 19.4 Mise à jour

| Commande                | Fonction             | Quand l'utiliser                       |
| ----------------------- | -------------------- | -------------------------------------- |
| `hermes update`         | Mettre à jour Hermes | Hebdomadaire ou quand nouvelle version |
| `hermes config migrate` | Migrer la config     | Après mise à jour majeure              |

---

## 19.5 Diagnostic

| Commande                    | Fonction                 | Quand l'utiliser          |
| --------------------------- | ------------------------ | ------------------------- |
| `hermes doctor`             | Diagnostic général       | Problèmes de démarrage    |
| `hermes config check`       | Vérifier configuration   | Erreurs de config         |
| `hermes logs --follow`      | Logs en temps réel       | Debugging                 |
| `hermes logs --level error` | Logs d'erreur uniquement | Trouver la cause d'un bug |
| `hermes usage`              | Usage tokens             | Surveiller les coûts      |
| `hermes mcp list`           | Lister serveurs MCP      | Vérifier MCP              |
| `hermes tools list`         | Lister tools disponibles | Vérifier tools            |
| `hermes skills list`        | Lister skills installés  | Vérifier skills           |

---

## 19.6 Git

| Commande                      | Fonction         | Quand l'utiliser          |
| ----------------------------- | ---------------- | ------------------------- |
| `cd ~/.hermes && git init`    | Initialiser Git  | Pour versionner la config |
| `git add config.yaml SOUL.md` | Ajouter fichiers | Avant commit              |
| `git commit -m "config: ..."` | Commiter         | Après changement validé   |
| `git push`                    | Pusher           | Sauvegarde distante       |

---

## 19.7 Python

| Commande                     | Fonction                  | Quand l'utiliser        |
| ---------------------------- | ------------------------- | ----------------------- |
| `uv pip install -e ".[all]"` | Installer dépendances     | Après clone ou problème |
| `uv pip list`                | Lister packages installés | Vérifier env            |
| `python --version`           | Vérifier Python           | Diagnostic              |

---

## 19.8 Logs

| Commande                     | Fonction             | Quand l'utiliser   |
| ---------------------------- | -------------------- | ------------------ |
| `hermes logs`                | Afficher logs        | Debugging          |
| `hermes logs --follow`       | Logs en temps réel   | Monitorage         |
| `hermes logs --grep "error"` | Filtrer par motif    | Trouver une erreur |
| `hermes logs --tail 100`     | Dernières 100 lignes | Vue rapide         |

---

## 19.9 Environnement

| Commande             | Fonction                  | Quand l'utiliser        |
| -------------------- | ------------------------- | ----------------------- |
| `echo $HERMES_HOME`  | Voir le répertoire Hermes | Savoir où est l'install |
| `cat ~/.hermes/.env` | Voir les variables        | Vérifier secrets        |
| `export VAR=value`   | Définir variable          | Session courante        |

---

## 19.10 Réseau

| Commande                         | Fonction            | Quand l'utiliser  |
| -------------------------------- | ------------------- | ----------------- |
| `curl -I https://api.openai.com` | Tester connectivité | Problème réseau   |
| `ping api.openai.com`            | Tester reachability | Diagnostic réseau |
| `nslookup api.openai.com`        | Tester DNS          | Problème DNS      |

---

!!! success "Résumé du Chapitre 19"

**Top 10 des commandes à connaître :**

1. `hermes setup` — Configuration
2. `hermes` — Démarrer
3. `hermes update` — Mettre à jour
4. `hermes doctor` — Diagnostic
5. `hermes logs --follow` — Logs
6. `hermes config check` — Vérifier config
7. `hermes usage` — Usage tokens
8. `hermes backup` — Sauvegarder
9. `hermes import` — Restaurer
10. `Ctrl+C` — Arrêter

---