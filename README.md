# 📘 HERMES AGENT — ULTIMATE HANDBOOK

> **Comprendre · Configurer · Automatiser · Maîtriser**

Documentation technique moderne pour Hermes Agent, générée avec Material for MkDocs.

🌐 **Version en ligne :** https://0colocbob0-hermes.github.io/hermes-guide/

🐙 **Dépôt :** https://github.com/0colocbob0-hermes/hermes-guide

---

## 📋 SOMMAIRE

- [Objectif](#-objectif)
- [Organisation des fichiers](#-organisation-des-fichiers)
- [Dépendances](#-dépendances)
- [Installation](#-installation)
- [Lancement local](#-lancement-local)
- [Build HTML](#-build-html)
- [Génération PDF](#-génération-pdf)
- [Modification d'un chapitre](#-modification-dun-chapitre)
- [Ajout d'un chapitre](#-ajout-dun-chapitre)
- [Reconstruction complète](#-reconstruction-complète)
- [Structure de navigation](#-structure-de-navigation)
- [Fonctionnalités](#-fonctionnalités)

---

## 🎯 OBJECTIF

Transformer le guide Hermes Agent Markdown en une **documentation technique de référence** :

- ✅ Site HTML interactif et moderne
- ✅ PDF premium dérivé de la même source
- ✅ Markdown conservé comme source éditable
- ✅ Navigation hiérarchisée
- ✅ Recherche full-text
- ✅ Mode clair/sombre
- ✅ Design sobre et technique

---

## 📁 ORGANISATION DES FICHIERS

```
hermes-guide/
│
├── source/                          # Source originale (ne pas modifier)
│   └── hermes-guide-ultime.md       # Fichier Markdown original intact
│
├── docs/                            # Documentation MkDocs
│   ├── index.md                     # Page d'accueil
│   ├── 01-presentation.md           # Chapitres découpés
│   ├── 02-installation.md
│   ├── ...
│   ├── 21-roadmap.md
│   │
│   ├── assets/                      # Assets statiques
│   │   ├── css/
│   │   ├── js/
│   │   │   └── mermaid-init.js      # Initialisation Mermaid
│   │   ├── images/
│   │   └── diagrams/
│   │
│   ├── stylesheets/
│   │   └── extra.css                # CSS personnalisé premium
│   │
│   └── hooks/
│       └── mermaid-fix.py           # Hook pour Mermaid
│
├── scripts/                         # Scripts utilitaires
│   └── split-chapters.py            # Découpage des chapitres
│
├── exports/                         # Exports (PDF, etc.)
│   └── Hermes-Agent-Ultimate-Guide.pdf
│
├── site/                            # Site généré localement (non versionné)
│
├── mkdocs.yml                       # Configuration MkDocs
├── requirements.txt                 # Dépendances Python
└── README.md                        # Ce fichier
```

---

## 📦 DÉPENDANCES

### Requises

| Package                      | Version | Rôle                         |
| ---------------------------- | ------- | ---------------------------- |
| `mkdocs`                     | ≥1.6,<2  | Core                         |
| `mkdocs-material`            | ≥9.7,<10 | Thème Material               |
| `mkdocs-material-extensions` | ≥1.3,<2  | Extensions Material          |
| `mkdocs-print-site-plugin`   | ≥2.8,<3  | Version imprimable           |
| `pymdown-extensions`         | ≥10.15,<11 | Extensions Markdown avancées |
| `Pygments`                   | ≥2.19,<3 | Coloration syntaxique        |
| `mike`                       | ≥2,<3    | Versioning (optionnel)       |

### Optionnelle (pour export PDF direct)

| Package                    | Version | Rôle              |
| -------------------------- | ------- | ----------------- |
| `mkdocs-to-pdf`            | ≥0.4.0  | Export PDF direct |

---

## 🚀 INSTALLATION

### 1. Installer Python (si nécessaire)

```powershell
# Vérifier Python
python --version

# Doit afficher Python 3.8+
```

### 2. Créer un environnement virtuel (recommandé)

```powershell
cd C:\hermes-guide

# Créer l'environnement
python -m venv venv

# Activer l'environnement
.\venv\Scripts\Activate.ps1
```

### 3. Installer les dépendances

```powershell
# Installer MkDocs, Material et le plugin d'impression
pip install -r requirements.txt

# Vérifier l'installation
mkdocs --version
```

---

## ▶️ LANCEMENT LOCAL

### Démarrer le serveur de développement

```powershell
cd C:\hermes-guide
mkdocs serve
```

**Résultat attendu :**

```
INFO     -  Building documentation...
INFO     -  Cleaning site directory
INFO     -  Documentation built in 0.XX seconds
INFO     -  [12:34:56] Watching paths for changes: 'docs', 'mkdocs.yml'
INFO     -  [12:34:56] Serving on http://127.0.0.1:8000/
```

### Accéder au site

Ouvrez votre navigateur à l'adresse : **http://127.0.0.1:8000**

**Fonctionnalités du serveur local :**

- ✅ Rebuild automatique lors des modifications
- ✅ Navigation instantanée
- ✅ Recherche fonctionnelle
- ✅ Mode clair/sombre

---

## 🔨 BUILD HTML

### Générer le site statique

```powershell
cd C:\hermes-guide
mkdocs build
```

**Résultat attendu :**

```
INFO     -  Cleaning site directory
INFO     -  Building documentation to directory: C:\hermes-guide\site
INFO     -  Documentation built in X.XX seconds
```

### Servir le site buildé

```powershell
# Avec Python
cd site
python -m http.server 8080

# Puis ouvrir http://localhost:8080
```

---

## 📄 GÉNÉRATION PDF

### Méthode recommandée (qualité premium)

1. **Lancer le serveur** :

   ```powershell
   mkdocs serve
   ```

2. **Ouvrir** : http://127.0.0.1:8000/print-site/

3. **Imprimer** : `Ctrl+P` → "Enregistrer au format PDF"

4. **Options** :
   - Marges : **Aucune**
   - Graphiques d'arrière-plan : **Coché**
   - En-têtes/pieds de page : **Décoché**

5. **Enregistrer sous** : `exports\Hermes-Agent-Ultimate-Guide.pdf`

**Instructions détaillées :** Voir `exports\INSTRUCTIONS-PDF.md`

---

## ✏️ MODIFICATION D'UN CHAPITRE

### 1. Ouvrir le fichier Markdown

```powershell
# Exemple : modifier le chapitre 5 (Modèles IA)
code C:\hermes-guide\docs\05-modeles.md
```

### 2. Modifier le contenu

- Utiliser la syntaxe Markdown standard
- Les admonitions : `!!! note "Titre"`
- Les blocs de code : \`\`\`python ... \`\`\`
- Les tableaux : `| Col1 | Col2 |`

### 3. Sauvegarder

Le serveur local rebuild automatiquement.

### 4. Vérifier le rendu

Actualiser la page dans le navigateur.

---

## ➕ AJOUT D'UN CHAPITRE

### 1. Créer le fichier Markdown

```powershell
# Exemple : ajouter un chapitre 22
new-item C:\hermes-guide\docs\22-nouveau-chapitre.md
```

### 2. Ajouter le frontmatter

```markdown
---
title: "NOUVEAU CHAPITRE"
---

# Titre du chapitre

Contenu...
```

### 3. Mettre à jour mkdocs.yml

Ajouter dans la section `nav:` :

```yaml
nav:
  - ...
  - Nouveau:
      - 22-nouveau-chapitre.md
```

### 4. Vérifier

```powershell
mkdocs serve
```

---

## 🔄 RECONSTRUCTION COMPLÈTE

### Nettoyage

```powershell
# Nettoyer puis reconstruire
mkdocs build --clean
```

### Reconstruction

```powershell
# Build complet en mode strict : les avertissements deviennent des erreurs
mkdocs build --strict

# Vérifier les warnings
Get-Content C:\hermes-guide\site\index.html
```

---

## 🌐 PUBLICATION

Chaque push sur `main` reconstruit automatiquement la documentation via GitHub Actions et la publie sur GitHub Pages.

```powershell
git add .
git commit -m "docs: mettre à jour le guide"
git push origin main
```

## 🧭 STRUCTURE DE NAVIGATION

```
DÉMARRAGE
├── Présentation (01-presentation.md)
├── Installation (02-installation.md)
└── Structure (03-structure.md)

CONFIGURATION
├── Configuration (04-configuration.md)
├── Modèles IA (05-modeles.md)
└── Tools (06-tools.md)

EXTENSIONS
├── Skills (07-skills.md)
└── MCP (08-mcp.md)

AUTOMATISATION
├── Mémoire (09-memoire.md)
├── Automatisations (10-automatisations.md)
└── Agents (11-agents.md)

MÉTHODOLOGIE
├── Prompts (12-prompts.md)
├── Git et sauvegarde (13-git-sauvegarde.md)
└── Sécurité (14-securite.md)

EXPLOITATION
├── Diagnostic (15-diagnostic.md)
├── Optimisation (16-optimisation.md)
└── Cas pratiques (17-cas-pratiques.md)

AVANCÉ
└── Niveau avancé (18-avance.md)

RÉFÉRENCES
├── Commandes (19-commandes.md)
├── Glossaire (20-glossaire.md)
└── Roadmap (21-roadmap.md)
```

---

## ✨ FONCTIONNALITÉS

### Navigation

- ✅ Menu latéral fixe
- ✅ Navigation hiérarchique
- ✅ Table des matières du chapitre
- ✅ Boutons précédent/suivant
- ✅ Retour en haut de page
- ✅ Breadcrumbs

### Recherche

- ✅ Recherche full-text locale
- ✅ Suggestions pendant la frappe
- ✅ Surlignage des résultats
- ✅ Navigation dans les résultats

### Thèmes

- ✅ Mode clair (défaut système)
- ✅ Mode sombre (défaut système)
- ✅ Bascule manuelle
- ✅ Persistance du choix

### Contenu

- ✅ Coloration syntaxique (50+ langages)
- ✅ Bouton Copier sur les blocs de code
- ✅ Annotations de code
- ✅ Admonitions (note, tip, warning, danger, etc.)
- ✅ Diagrammes Mermaid
- ✅ Tableaux responsives
- ✅ Checklists interactives
- ✅ Pieds de page

### Responsive

- ✅ PC (cible principale)
- ✅ Tablette
- ✅ Smartphone

---

## 🛠️ COMMANDES UTILES

| Commande                          | Fonction                        |
| --------------------------------- | ------------------------------- |
| `mkdocs serve`                    | Serveur de développement        |
| `mkdocs build`                    | Générer le site statique        |
| `mkdocs build --clean`            | Build avec nettoyage            |
| `mkdocs build --strict`           | Build avec erreurs sur warnings |
| `pip install -r requirements.txt` | Installer dépendances           |
| `pip freeze > requirements.txt`   | Figer dépendances               |

---

## 📊 QUALITÉ ET VALIDATION

### Vérifications avant publication

```powershell
# Build strict (erreurs sur warnings)
mkdocs build --strict

# Vérifier les liens
mkdocs build --strict 2>&1 | Select-String "warning"
```

### Checklist qualité

- [ ] Aucun lien cassé
- [ ] Aucune ancre invalide
- [ ] Tous les chapitres accessibles
- [ ] Navigation précédente/suivante fonctionnelle
- [ ] Recherche opérationnelle
- [ ] Mode clair lisible
- [ ] Mode sombre lisible
- [ ] Tableaux responsives
- [ ] Blocs de code non-débordants
- [ ] Diagrammes Mermaid rendus
- [ ] PDF généré correctement

---

## 🔗 LIENS UTILES

- **MkDocs :** https://www.mkdocs.org/
- **Material for MkDocs :** https://squidfunk.github.io/mkdocs-material/
- **Markdown Guide :** https://www.markdownguide.org/
- **Mermaid :** https://mermaid.js.org/
- **PyMdown Extensions :** https://facelessuser.github.io/pymdown-extensions/

---

## 📝 LICENSE

Documentation technique sous licence **CC BY-SA 4.0**

Partageable, modifiable, attribuable.

---

## 👥 CONTRIBUTION

1. Fork le projet
2. Créer une branche : `git checkout -b feature/amélioration`
3. Modifier les fichiers Markdown dans `docs/`
4. Tester localement : `mkdocs serve`
5. Commit : `git commit -m "feat: amélioration documentation"`
6. Push : `git push origin feature/amélioration`
7. Ouvrir une Pull Request

---

**Édition 2026** — Dernière mise à jour : Août 2026
