const languageLabels = {
  bash: 'Command line',
  sh: 'Command line',
  sql: 'SQL',
  yaml: 'YAML',
  json: 'JSON',
  text: 'Text',
};

for (const code of document.querySelectorAll('.learning-prose pre > code')) {
  const pre = code.parentElement;
  const language = [...code.classList].find(name => name.startsWith('language-'))?.slice(9);

  const snippet = document.createElement('div');
  snippet.className = 'snippet';

  const bar = document.createElement('div');
  bar.className = 'snippet-bar';

  const label = document.createElement('span');
  label.textContent = languageLabels[language] ?? 'Code';

  const button = document.createElement('button');
  button.className = 'snippet-copy';
  button.type = 'button';
  button.textContent = 'Copy';
  const buttonLabel = `Copy ${label.textContent.toLowerCase()} block`;
  button.setAttribute('aria-label', buttonLabel);

  const status = document.createElement('span');
  status.setAttribute('role', 'status');

  bar.append(label, button, status);
  pre.before(snippet);
  snippet.append(bar, pre);

  let reset;
  button.addEventListener('click', async () => {
    clearTimeout(reset);
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = 'Copied';
      status.textContent = 'Copied to clipboard.';
    } catch {
      const selection = window.getSelection();
      if (!selection) {
        status.textContent = 'Select and copy the code manually.';
        return;
      }
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Code selected. Press Ctrl+C or Command+C to copy.';
    }
    reset = setTimeout(() => {
      button.textContent = 'Copy';
      status.textContent = '';
    }, 5000);
  });
}
