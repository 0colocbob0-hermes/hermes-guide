"""
HERMES AGENT — ULTIMATE HANDBOOK
Hook pour corriger l'affichage Mermaid
"""

import re
from bs4 import BeautifulSoup


def on_page_content(html, page, config, files):
    """
    Hook appelé après le rendu du contenu Markdown.
    Permet de corriger/ajuster le HTML généré.
    """
    soup = BeautifulSoup(html, 'html.parser')
    
    # Ajouter un attribut data-original-content aux éléments mermaid
    for mermaid_div in soup.find_all('div', class_='mermaid'):
        content = mermaid_div.get_text(strip=True)
        mermaid_div['data-original-content'] = content
    
    return str(soup)
