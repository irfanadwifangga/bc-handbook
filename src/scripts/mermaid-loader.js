import mermaid from 'mermaid';

const DARK_DEFAULTS = {
  fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
  surface: '#111111',
  surface2: '#1a1a1a',
  text: '#ededed',
  accent: '#2dd4bf',
};

const LIGHT_DEFAULTS = {
  fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
  surface: '#fafafa',
  surface2: '#f4f4f5',
  text: '#171717',
  accent: '#0f766e',
};

let renderSeq = 0;
let initializedTheme = null;
let themeObserverStarted = false;

function readCssValue(styles, name, fallback) {
  const value = styles.getPropertyValue(name).trim();
  return value && !value.includes('var(') ? value : fallback;
}

function getMermaidConfig() {
  const isDark = document.documentElement.dataset.theme !== 'light';
  const defaults = isDark ? DARK_DEFAULTS : LIGHT_DEFAULTS;
  const styles = getComputedStyle(document.documentElement);

  return {
    themeKey: isDark ? 'dark' : 'light',
    config: {
      startOnLoad: false,
      theme: isDark ? 'dark' : 'neutral',
      securityLevel: 'loose',
      themeVariables: {
        fontFamily: readCssValue(styles, '--bc-font-sans', defaults.fontFamily),
        primaryColor: readCssValue(styles, '--bc-surface-2', defaults.surface2),
        primaryTextColor: readCssValue(styles, '--bc-text', defaults.text),
        primaryBorderColor: readCssValue(styles, '--bc-accent', defaults.accent),
        lineColor: readCssValue(styles, '--bc-accent', defaults.accent),
        secondaryColor: readCssValue(styles, '--bc-surface-2', defaults.surface2),
        tertiaryColor: readCssValue(styles, '--bc-surface', defaults.surface),
        edgeLabelBackground: readCssValue(styles, '--bc-surface', defaults.surface),
        textColor: readCssValue(styles, '--bc-text', defaults.text),
        nodeBorder: readCssValue(styles, '--bc-accent', defaults.accent),
        clusterBkg: readCssValue(styles, '--bc-surface', defaults.surface),
      },
    },
  };
}

function ensureMermaidInitialized() {
  const { themeKey, config } = getMermaidConfig();
  if (initializedTheme !== themeKey) {
    mermaid.initialize(config);
    initializedTheme = themeKey;
  }
}

function renderSvgInto(container, rawCode) {
  const id = `bc-mermaid-svg-${++renderSeq}`;
  mermaid
    .render(id, rawCode)
    .then(({ svg }) => {
      container.innerHTML = svg;
    })
    .catch((err) => {
      console.warn('Gagal merender diagram Mermaid:', err);
    });
}

function rerenderOnThemeChange() {
  if (themeObserverStarted) return;
  themeObserverStarted = true;

  const observer = new MutationObserver(() => {
    const wrappers = document.querySelectorAll('.bc-mermaid-wrapper[data-mermaid-source]');
    if (!wrappers.length) return;

    const currentTheme = document.documentElement.dataset.theme !== 'light' ? 'dark' : 'light';
    if (currentTheme === initializedTheme) return;

    ensureMermaidInitialized();
    wrappers.forEach((wrapper) => {
      const rawCode = wrapper.dataset.mermaidSource;
      if (rawCode) renderSvgInto(wrapper, rawCode);
    });
  });

  observer.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['data-theme'],
  });
}

function renderMermaidBlocks() {
  // Cari blok kode mermaid Expressive Code atau pre.mermaid
  const targets = document.querySelectorAll('.expressive-code pre[data-language="mermaid"], pre.mermaid, code.language-mermaid');
  if (!targets.length) return;

  ensureMermaidInitialized();
  rerenderOnThemeChange();

  targets.forEach((target) => {
    const parent = target.closest('.expressive-code') || target.parentElement;
    if (!parent || parent.dataset.mermaidRendered) return;
    parent.dataset.mermaidRendered = 'true';

    const rawCode = target.textContent?.trim() || '';
    if (!rawCode) return;

    const container = document.createElement('div');
    container.className = 'bc-mermaid-wrapper';
    container.id = `mermaid-${++renderSeq}`;
    container.dataset.mermaidSource = rawCode;

    mermaid
      .render(`bc-mermaid-svg-${++renderSeq}`, rawCode)
      .then(({ svg }) => {
        container.innerHTML = svg;
        parent.replaceWith(container);
      })
      .catch((err) => {
        console.warn('Gagal merender diagram Mermaid:', err);
      });
  });
}

if (typeof window !== 'undefined') {
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', renderMermaidBlocks);
  } else {
    renderMermaidBlocks();
  }
  document.addEventListener('astro:page-load', renderMermaidBlocks);
}
