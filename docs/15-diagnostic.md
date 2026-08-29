---
title: "DIAGNOSTIC"
---

# DIAGNOSTIC

## 15.1 Arbre de dépannage

### Hermes ne démarre pas

```
Hermes ne démarre pas
│
├── Python installé ?
│   ├── OUI → Continue
│   └── NON → Installer Python 3.11+
│
├── Dépendances installées ?
│   ├── OUI → Continue
│   └── NON → `uv pip install -e ".[all]"`
│
├── Configuration valide ?
│   ├── OUI → Continue
│   └── NON → `hermes config check`
│
├── Modèle configuré ?
│   ├── OUI → Continue
│   └── NON → `hermes model`
│
├── API key valide ?
│   ├── OUI → Continue
│   └── NON → Vérifier .env
│
└── Logs d'erreur ?
    → `hermes logs`
```

---

## 15.2 Problèmes fréquents

### Modèle inaccessible

**Symptômes :**

```
Error: Failed to connect to model provider
```

**Diagnostic :**

```bash
# 1. Vérifier la config
hermes config get model

# 2. Tester la connexion
curl -I https://api.openai.com  # Ou le provider utilisé

# 3. Vérifier API key
echo $OPENAI_API_KEY  # Doit afficher une valeur

# 4. Tester manuellement
curl -H "Authorization: Bearer $OPENAI_API_KEY" \
     https://api.openai.com/v1/models
```

**Solutions :**

```bash
# Régénérer API key
hermes model  # Reconfigurer

# Vérifier quota
# Dashboard du provider → Usage

# Changer de provider
hermes config set model.provider openrouter
```

---

### API key invalide

**Symptômes :**

```
Error: Invalid API key
Authentication failed
```

**Diagnostic :**

```bash
# Vérifier .env
cat ~/.hermes/.env | grep API_KEY

# Tester la key
curl -H "Authorization: Bearer $(grep OPENAI_API_KEY ~/.hermes/.env | cut -d= -f2)" \
     https://api.openai.com/v1/models
```

**Solutions :**

```bash
# 1. Régénérer la key sur le dashboard du provider
# 2. Mettre à jour .env
echo "OPENAI_API_KEY=nouvelle-key" >> ~/.hermes/.env

# 3. Redémarrer Hermes
hermes gateway restart  # Si gateway active
```

---

### MCP absent

**Symptômes :**

```
No MCP servers configured
Tools MCP not available
```

**Diagnostic :**

```bash
# 1. Vérifier config
hermes config get mcp_servers

# 2. Lister serveurs
hermes mcp list

# 3. Tester démarrage manuel
npx -y @modelcontextprotocol/server-github
```

**Solutions :**

```bash
# Ajouter un serveur
hermes config set mcp_servers.github.command npx
hermes config set mcp_servers.github.args '["-y", "@modelcontextprotocol/server-github"]'

# Vérifier env vars
echo $GITHUB_TOKEN  # Doit être défini

# Redémarrer
hermes gateway restart
```

---

### Tool non détecté

**Symptômes :**

```
Tool 'mon_tool' not found
```

**Diagnostic :**

```bash
# 1. Lister tools disponibles
hermes tools list

# 2. Vérifier activation
hermes config get tools.mon_tool.enabled

# 3. Vérifier logs
hermes logs | grep -i tool
```

**Solutions :**

```bash
# Activer le tool
hermes config set tools.mon_tool.enabled true

# Recharger
hermes gateway restart
```

---

### Skill non déclenché

**Symptômes :**

```
Le skill ne se déclenche pas
```

**Diagnostic :**

```bash
# 1. Lister skills
hermes skills list

# 2. Vérifier triggers
hermes skills show mon-skill

# 3. Tester manuellement
hermes skills test mon-skill "trigger phrase"
```

**Solutions :**

```bash
# Vérifier le fichier SKILL.md
cat ~/.hermes/memory/skills_learned/mon-skill/SKILL.md

# Corriger triggers si nécessaire
# name: mon-skill
# trigger: /command, phrase de déclenchement

# Recharger
hermes skills reload
```

---

### Erreurs Python

**Symptômes :**

```
ModuleNotFoundError: No module named 'xxx'
ImportError: ...
```

**Solutions :**

```bash
# Réinstaller dépendances
cd ~/.hermes/hermes-agent
uv pip install -e ".[all]"

# Ou dépendance spécifique
uv pip install nom-du-module

# Vérifier environnement
uv pip list
```

---

### Dépendances

**Symptômes :**

```
Command 'npx' not found
ffmpeg not installed
```

**Solutions :**

```bash
# Node.js (pour npx)
curl -fsSL https://nodejs.org/install.sh | bash

# ffmpeg
sudo apt install ffmpeg  # Linux
brew install ffmpeg      # macOS
choco install ffmpeg     # Windows

# ripgrep
sudo apt install ripgrep  # Linux
brew install ripgrep      # macOS
```

---

### Timeout

**Symptômes :**

```
Timeout exceeded
Request timed out after 30s
```

**Solutions :**

```yaml
# Augmenter timeout
tools:
  shell:
    timeout: 120 # Secondes
  browser:
    timeout: 180

mcp_servers:
  github:
    timeout: 60
```

---

### Problème réseau

**Symptômes :**

```
Connection refused
Network is unreachable
```

**Diagnostic :**

```bash
# Tester connectivité
ping api.openai.com

# Tester DNS
nslookup api.openai.com

# Tester proxy
echo $HTTP_PROXY
echo $HTTPS_PROXY
```

**Solutions :**

```bash
# Configurer proxy si nécessaire
export HTTPS_PROXY=http://proxy:port
hermes config set proxy.http http://proxy:port

# Firewall
sudo ufw allow out to api.openai.com
```

---

### Problème d'autorisation

**Symptômes :**

```
Permission denied
Access denied
```

**Solutions :**

```bash
# Vérifier permissions fichiers
ls -la ~/.hermes/

# Corriger
chmod 700 ~/.hermes/
chmod 600 ~/.hermes/.env

# Vérifier user
whoami  # Doit être le propriétaire
```

---

### Consommation mémoire excessive

**Symptômes :**

```
Out of memory
Killed
```

**Diagnostic :**

```bash
# Vérifier usage
ps aux | grep hermes

# Logs
hermes logs | grep -i memory
```

**Solutions :**

```yaml
# Limiter contexte
model:
  max_tokens: 4096

memory:
  max_sessions: 50

# Redémarrer
hermes gateway restart

# Ou augmenter RAM swap
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

### Consommation de tokens excessive

**Symptômes :**

```
Facture API élevée
Quota dépassé
```

**Diagnostic :**

```bash
# Vérifier usage
hermes usage

# Dashboard provider → Usage
```

**Solutions :**

```yaml
# Utiliser modèles moins chers
model:
  provider: openrouter
  name: openai/gpt-4o-mini  # Au lieu de gpt-4o

# Compresser contexte
memory:
  auto_summarize: true

# Désactiver skills inutiles
hermes skills disable skill-inutile
```

---

## 15.3 Commandes de diagnostic

```bash
# État général
hermes doctor

# Configuration
hermes config check

# Logs en temps réel
hermes logs --follow

# Logs filtrés
hermes logs --level error
hermes logs --grep "timeout"

# Usage tokens
hermes usage

# Tests
hermes test model
hermes test mcp
hermes test tools

# État gateway
hermes gateway status

# État cron
hermes cron status
```

---

!!! success "Résumé du Chapitre 15"

**Arbre de diagnostic :**

1. Python → 2. Dépendances → 3. Config → 4. Modèle → 5. API key → 6. Logs

**Commandes clés :**

- `hermes doctor` — Diagnostic général
- `hermes config check` — Vérifier config
- `hermes logs --follow` — Logs en temps réel
- `hermes usage` — Usage tokens

**Problèmes fréquents :**

- Modèle inaccessible → Vérifier API key, connexion
- MCP absent → Config + env vars
- Tool non détecté → Activer dans config
- Timeout → Augmenter timeout

---