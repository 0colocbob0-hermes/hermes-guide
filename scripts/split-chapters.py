"""
HERMES AGENT — ULTIMATE HANDBOOK
Script de découpage du fichier Markdown source en chapitres individuels
"""

import re
from pathlib import Path

# Chemins résolus depuis la racine du dépôt pour rester portable.
REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILE = REPO_ROOT / "source" / "hermes-guide-ultime.md"
DOCS_DIR = REPO_ROOT / "docs"

# Mapping des chapitres
CHAPTERS = {
    1: ("01-presentation.md", "PRÉSENTATION DE HERMES"),
    2: ("02-installation.md", "INSTALLATION"),
    3: ("03-structure.md", "STRUCTURE DES FICHIERS"),
    4: ("04-configuration.md", "CONFIGURATION"),
    5: ("05-modeles.md", "LES MODÈLES IA"),
    6: ("06-tools.md", "TOOLS"),
    7: ("07-skills.md", "SKILLS"),
    8: ("08-mcp.md", "MCP — MODEL CONTEXT PROTOCOL"),
    9: ("09-memoire.md", "MÉMOIRE ET CONTEXTE"),
    10: ("10-automatisations.md", "AUTOMATISATIONS"),
    11: ("11-agents.md", "AGENTS SPÉCIALISÉS"),
    12: ("12-prompts.md", "PROMPTS EFFICACES"),
    13: ("13-git-sauvegarde.md", "GIT ET SAUVEGARDE"),
    14: ("14-securite.md", "SÉCURITÉ"),
    15: ("15-diagnostic.md", "DIAGNOSTIC"),
    16: ("16-optimisation.md", "OPTIMISATION"),
    17: ("17-cas-pratiques.md", "CAS PRATIQUES"),
    18: ("18-avance.md", "NIVEAU AVANCÉ"),
    19: ("19-commandes.md", "COMMANDES ESSENTIELLES"),
    20: ("20-glossaire.md", "GLOSSAIRE"),
    21: ("21-roadmap.md", "ROADMAP D'APPRENTISSAGE"),
}

# Frontmatter pour MkDocs
FRONTMATTER_TEMPLATE = """---
title: "{title}"
---

"""


def extract_chapter(content: str, chapter_num: int, chapter_title: str) -> str:
    """Extrait le contenu d'un chapitre du fichier source."""
    
    # Pattern pour trouver le début du chapitre
    # Gère les variations de formatage
    patterns = [
        rf"^# {chapter_num}\. {re.escape(chapter_title)}$",
        rf"^# {chapter_num}: {re.escape(chapter_title)}$",
        rf"^# {chapter_num} - {re.escape(chapter_title)}$",
    ]
    
    start_pos = -1
    for pattern in patterns:
        match = re.search(pattern, content, re.MULTILINE | re.IGNORECASE)
        if match:
            start_pos = match.start()
            break
    
    if start_pos == -1:
        print(f"⚠️ Chapitre {chapter_num} non trouvé: {chapter_title}")
        return None
    
    # Trouver le début du chapitre suivant
    next_chapter_num = chapter_num + 1
    if next_chapter_num in CHAPTERS:
        next_title = CHAPTERS[next_chapter_num][1]
        next_patterns = [
            rf"^# {next_chapter_num}\. {re.escape(next_title)}$",
            rf"^# {next_chapter_num}: {re.escape(next_title)}$",
            rf"^# {next_chapter_num} - {re.escape(next_title)}$",
        ]
        
        end_pos = len(content)
        for pattern in next_patterns:
            match = re.search(pattern, content, re.MULTILINE | re.IGNORECASE)
            if match and match.start() > start_pos:
                end_pos = min(end_pos, match.start())
    else:
        end_pos = len(content)
    
    # Extraire le contenu
    chapter_content = content[start_pos:end_pos].strip()
    
    # Nettoyer le titre principal pour MkDocs
    chapter_content = re.sub(
        rf"^# {chapter_num}[\.\-:]?\s*{re.escape(chapter_title)}$",
        f"# {chapter_title}",
        chapter_content,
        flags=re.MULTILINE | re.IGNORECASE
    )
    
    # Ajouter le frontmatter
    frontmatter = FRONTMATTER_TEMPLATE.format(title=chapter_title)
    
    return frontmatter + chapter_content


def convert_ascii_diagrams_to_mermaid(content: str) -> str:
    """
    Convertit certains diagrammes ASCII en Mermaid lorsque cela améliore la lisibilité.
    Conserve l'ASCII lorsqu'il est particulièrement lisible.
    """
    
    # Exemple: Conversion simple de flux
    # Cette fonction peut être étendue pour détecter plus de patterns
    
    # Pattern pour les diagrammes de flux simples
    # User → Hermes → LLM → Tool → Result
    mermaid_patterns = [
        # Boucle agentique
        (
            r'```\n(┌─────────────┐\n│  Perception │.*?▼.*?┌─────────────┐.*? boucle infinie.*?```\n)',
            lambda m: convert_agent_loop_to_mermaid(m.group(1))
        ),
    ]
    
    # Pour l'instant, on conserve l'ASCII car il est bien fait
    # Cette fonction pourra être étendue plus tard
    
    return content


def convert_agent_loop_to_mermaid(ascii_art: str) -> str:
    """Convertit la boucle agentique ASCII en Mermaid."""
    # Fonction placeholder pour conversion future
    return f"```mermaid\nflowchart TD\n    A[Perception] --> B[Raisonnement]\n    B --> C[Action]\n    C --> D[Rétroaction]\n    D --> A\n```\n"


def process_admonitions(content: str) -> str:
    """
    Convertit les sections importantes en admonitions MkDocs.
    """
    
    # Convertir "📝 RÉSUMÉ DU CHAPITRE" en admonition
    content = re.sub(
        r'## 📝 RÉSUMÉ DU CHAPITRE (\d+)',
        r'!!! success "Résumé du Chapitre \1"',
        content
    )
    
    # Convertir les tableaux "❌ Mauvais" / "✅ Bon" en admonitions
    content = re.sub(
        r'### ❌ Mauvais',
        r'!!! danger "Mauvais"',
        content
    )
    
    content = re.sub(
        r'### ✅ Bon',
        r'!!! success "Bon"',
        content
    )
    
    # Convertir les avertissements
    content = re.sub(
        r'> \*\*Important :\*\*',
        r'!!! warning "Important"',
        content,
        flags=re.MULTILINE
    )
    
    content = re.sub(
        r'> \*\*Note :\*\*',
        r'!!! note "Note"',
        content,
        flags=re.MULTILINE
    )
    
    return content


def fix_internal_links(content: str, chapter_num: int) -> str:
    """
    Corrige les liens internes pour qu'ils pointent vers les bons fichiers.
    """
    
    # Remplacer les ancres de chapitre par des liens vers les fichiers
    for num, (filename, title) in CHAPTERS.items():
        old_link = f"#{num}-"
        # Les ancres MkDocs sont générées automatiquement à partir des titres
        # On laisse MkDocs gérer les ancres internes au chapitre
        
    return content


def main():
    """Fonction principale de découpage."""
    
    print("🔪 HERMES GUIDE — Découpage du fichier source")
    print("=" * 60)
    
    # Lire le fichier source
    if not SOURCE_FILE.exists():
        print(f"❌ Fichier source non trouvé: {SOURCE_FILE}")
        return
    
    with open(SOURCE_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"✅ Fichier source lu: {len(content):,} caractères")
    print()
    
    # Traiter chaque chapitre
    for chapter_num, (filename, title) in CHAPTERS.items():
        print(f"📄 Traitement du chapitre {chapter_num}: {title}")
        
        # Extraire le chapitre
        chapter_content = extract_chapter(content, chapter_num, title)
        
        if chapter_content is None:
            continue
        
        # Processus de conversion
        chapter_content = convert_ascii_diagrams_to_mermaid(chapter_content)
        chapter_content = process_admonitions(chapter_content)
        chapter_content = fix_internal_links(chapter_content, chapter_num)
        
        # Écrire le fichier
        output_path = DOCS_DIR / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(chapter_content)
        
        print(f"   ✅ Écrit: {output_path}")
    
    print()
    print("=" * 60)
    print("✅ Découpage terminé !")
    print()
    print("📁 Fichiers créés dans:", DOCS_DIR)
    print()
    print("🚀 Prochaine étape: `mkdocs serve`")


if __name__ == "__main__":
    main()
