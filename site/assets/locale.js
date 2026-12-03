// This runs only at the neutral entry point. Direct language URLs stay stable.
(() => {
  let preference;
  try { preference = localStorage.getItem('portfolio-language'); } catch {}
  const browserLanguage = (navigator.languages?.[0] || navigator.language || 'en').toLowerCase();
  const language = ['zh', 'en'].includes(preference) ? preference : (browserLanguage.startsWith('zh') ? 'zh' : 'en');
  const url = new URL(language + '/', document.baseURI);
  url.search = location.search;
  url.hash = location.hash;
  location.replace(url);
})();
