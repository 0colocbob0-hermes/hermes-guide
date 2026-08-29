/** Initialisation Mermaid compatible avec la navigation instantanée et le thème. */

const hermesMermaidTheme = () => {
  const dark = document.body.getAttribute('data-md-color-scheme') === 'slate';
  return {
    dark,
    name: dark ? 'dark' : 'default',
    variables: {
      fontFamily: 'Inter, sans-serif',
      fontSize: '16px',
      primaryColor: dark ? '#1e1e2e' : '#ffffff',
      primaryTextColor: dark ? '#cdd6f4' : '#333333',
      primaryBorderColor: dark ? '#313244' : '#e0e0e0',
      lineColor: dark ? '#89b4fa' : '#0066cc',
      secondaryColor: dark ? '#313244' : '#f5f5f5',
      tertiaryColor: dark ? '#45475a' : '#e0e0e0'
    }
  };
};

const renderHermesMermaid = async () => {
  const theme = hermesMermaidTheme();
  const elements = document.querySelectorAll('.mermaid');
  if (!elements.length) return;

  mermaid.initialize({
    startOnLoad: false,
    theme: theme.name,
    themeVariables: theme.variables,
    flowchart: { useMaxWidth: true, htmlLabels: true, curve: 'basis', padding: 20, nodeSpacing: 50, rankSpacing: 50 },
    sequence: { useMaxWidth: true, boxMargin: 10, boxTextMargin: 5, noteMargin: 10, messageMargin: 40, messageAlign: 'center' }
  });

  await Promise.all([...elements].map(async (element, index) => {
    const source = element.dataset.originalContent || element.textContent.trim();
    const renderedTheme = element.dataset.renderedTheme;
    element.dataset.originalContent = source;
    if (renderedTheme === theme.name) return;

    try {
      const { svg } = await mermaid.render(`hermes-mermaid-${Date.now()}-${index}`, source);
      element.innerHTML = svg;
      element.dataset.renderedTheme = theme.name;
    } catch (error) {
      console.error('Erreur de rendu Mermaid:', error);
      element.innerHTML = '<div class="admonition danger"><p class="admonition-title">Erreur Mermaid</p><p>Impossible de rendre le diagramme. Vérifiez sa syntaxe.</p></div>';
    }
  }));
};

document$.subscribe(renderHermesMermaid);

new MutationObserver(renderHermesMermaid).observe(document.body, {
  attributes: true,
  attributeFilter: ['data-md-color-scheme']
});
