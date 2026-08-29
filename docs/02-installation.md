---
title: "INSTALLATION"
---

# INSTALLATION

## 2.1 Prérequis

Avant d'installer Hermes, assure-toi d'avoir :

| Élément                | Requis ? | Détails                                                    |
| ---------------------- | -------- | ---------------------------------------------------------- |
| **Système**            | ✅       | Linux, macOS, WSL2, Termux (Android), Windows (PowerShell) |
| **Git**                | ✅       | Souvent préinstallé (sinon l'installateur le gère)         |
| **Espace disque**      | ✅       | ~500 MB pour l'installation de base                        |
| **Connexion Internet** | ✅       | Pour le téléchargement et l'usage des modèles IA           |
| **Clé API**            | ⚠️       | Selon le modèle choisi (Nous Portal n'en nécessite pas)    |

## 2.2 Installation par plateforme

### 🐧 Linux / 🍎 macOS / WSL2 / Termux

#### Étape 1 : Télécharger et exécuter l'installateur

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

| Élément                     | Détails                                                                    |
| --------------------------- | -------------------------------------------------------------------------- |
| **Ce que fait la commande** | Télécharge le script d'installation et l'exécute immédiatement             |
| **Où l'exécuter**           | Dans ton terminal, dans n'importe quel répertoire                          |
| **Résultat attendu**        | Installation de Hermes dans `~/.hermes/` et ajout de `hermes` dans le PATH |

#### Étape 2 : Recharger le shell

```bash
source ~/.bashrc
```

_ou_

```bash
source ~/.zshrc
```

| Élément                     | Détails                                                               |
| --------------------------- | --------------------------------------------------------------------- |
| **Ce que fait la commande** | Recharge la configuration de ton shell pour que `hermes` soit reconnu |
| **Où l'exécuter**           | Dans le même terminal                                                 |
| **Résultat attendu**        | La commande `hermes` devient disponible                               |

!!! note "Note" Si tu utilises `zsh`, remplace `.bashrc` par `.zshrc`.

#### Étape 3 : Vérifier l'installation

```bash
hermes --version
```

**Résultat attendu :**

```
hermes-agent X.X.X
```

---

### 🪟 Windows (PowerShell)

#### Étape 1 : Ouvrir PowerShell en tant qu'administrateur

Fais `Windows + X` → **Windows PowerShell (admin)** ou **Terminal (admin)**

#### Étape 2 : Exécuter l'installateur

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

| Élément                     | Détails                                                             |
| --------------------------- | ------------------------------------------------------------------- |
| **Ce que fait la commande** | `irm` télécharge le script, `iex` l'exécute                         |
| **Où l'exécuter**           | PowerShell en tant qu'administrateur                                |
| **Résultat attendu**        | Installation de Hermes avec Python, Node.js, ripgrep, ffmpeg inclus |

#### Étape 3 : Vérifier l'installation

Ouvre un nouveau terminal PowerShell :

```powershell
hermes --version
```

**Résultat attendu :**

```
hermes-agent X.X.X
```

---

### 🐳 Docker

```bash
docker run -it --rm \
  -v ~/.hermes:/root/.hermes \
  nousresearch/hermes-agent:latest \
  hermes
```

| Élément                     | Détails                                           |
| --------------------------- | ------------------------------------------------- |
| **Ce que fait la commande** | Lance Hermes dans un conteneur Docker             |
| **Volume**                  | Monte `~/.hermes` pour préserver la configuration |
| **Résultat attendu**        | Hermes démarre en mode interactif                 |

---

### 📦 Nix / NixOS

```nix
# Dans ta configuration NixOS
services.hermes-agent = {
  enable = true;
  user = "ton-utilisateur";
  config = {
    # Ta configuration
  };
};
```

---

## 2.3 Premier lancement

Après l'installation, lance :

```bash
hermes setup
```

Cet assistant interactif va :

1. ✅ Vérifier les dépendances
2. ✅ Configurer les clés API (si nécessaire)
3. ✅ Choisir le modèle IA
4. ✅ Initialiser la mémoire
5. ✅ Tester la connexion

### Option rapide : Nous Portal

```bash
hermes setup --portal
```

**Avantage :** Utilise l'authentification OAuth — **pas de clé API à configurer manuellement**.

---

## 2.4 Vérification de l'installation

Après `hermes setup`, teste :

```bash
# 1. Vérifier la commande
hermes --version

# 2. Vérifier la configuration
hermes config check

# 3. Tester le modèle
hermes model

# 4. Lancer le chat
hermes

# Dans le chat, tape :
Bonjour, teste ta configuration.
```

**Si tout fonctionne :** Hermes répondra correctement.

---

## 2.5 Mise à jour

```bash
hermes update
```

| Élément                     | Détails                                                                 |
| --------------------------- | ----------------------------------------------------------------------- |
| **Ce que fait la commande** | Télécharge la dernière version, migre la config, redémarre les services |
| **Où l'exécuter**           | Dans n'importe quel terminal                                            |
| **Résultat attendu**        | Hermes est mis à jour vers la dernière version stable                   |

!!! warning "Important" Sur Windows, ferme l'application Desktop et tous les terminaux avant de mettre à jour.

---

## 2.6 Désinstallation propre

```bash
hermes uninstall
```

Pour une désinstallation manuelle complète :

```bash
# 1. Arrêter les services
hermes gateway stop  # Si la gateway est active

# 2. Supprimer l'installation
rm -rf ~/.hermes

# 3. Supprimer les binaires
rm ~/.local/bin/hermes  # Linux/macOS
# ou
del %LOCALAPPDATA%\hermes\bin\hermes.exe  # Windows
```

---

!!! success "Résumé du Chapitre 2"

| Plateforme           | Commande d'installation                                                           |
| -------------------- | --------------------------------------------------------------------------------- | ----- |
| **Linux/macOS/WSL2** | `curl -fsSL https://hermes-agent.nousresearch.com/install.sh                      | bash` |
| **Windows**          | `iex (irm https://hermes-agent.nousresearch.com/install.ps1)`                     |
| **Docker**           | `docker run -it --rm -v ~/.hermes:/root/.hermes nousresearch/hermes-agent:latest` |
| **NixOS**            | Module `services.hermes-agent`                                                    |

**Commandes essentielles :**

- `hermes setup` — Configuration initiale
- `hermes setup --portal` — Configuration rapide avec OAuth
- `hermes update` — Mise à jour
- `hermes uninstall` — Désinstallation

---