for (const figure of document.querySelectorAll('[data-walkthrough]')) {
  const notes = [...figure.querySelectorAll('.walk-notes li')];
  const nodes = [...figure.querySelectorAll('[data-node]')];
  const edges = [...figure.querySelectorAll('[data-edge-to]')];
  const play = figure.querySelector('[data-play]');
  const prev = figure.querySelector('[data-prev]');
  const next = figure.querySelector('[data-next]');
  const position = figure.querySelector('[data-position]');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0;
  let timer = null;

  function update() {
    nodes.forEach((node, i) => node.classList.toggle('current', i === current));
    edges.forEach(edge => edge.classList.toggle('current', Number(edge.dataset.edgeTo) === current));
    notes.forEach((note, i) => { note.hidden = i !== current; });
    prev.disabled = current === 0;
    next.disabled = current === notes.length - 1;
    play.textContent = timer !== null ? 'Pause' : current === notes.length - 1 ? 'Replay walkthrough' : 'Play walkthrough';
    const viewport = figure.querySelector('.walk-scroll');
    const node = nodes[current].getBoundingClientRect();
    const bounds = viewport.getBoundingClientRect();
    if (node.right > bounds.right || node.left < bounds.left) {
      viewport.scrollLeft += node.left + node.width / 2 - bounds.left - bounds.width / 2;
    }
    position.textContent = 'Step ' + (current + 1) + ' of ' + notes.length;
  }
  function stop() {
    clearInterval(timer);
    timer = null;
    update();
  }
  function move(delta) {
    current = Math.max(0, Math.min(notes.length - 1, current + delta));
    stop();
  }
  prev.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  play.addEventListener('click', () => {
    if (timer !== null) { stop(); return; }
    if (current === notes.length - 1) current = 0;
    timer = setInterval(() => {
      current++;
      if (current === notes.length - 1) stop();
      else update();
    }, 3500);
    update();
  });
  function respectMotionPreference() {
    stop();
    play.hidden = reduced.matches;
  }
  reduced.addEventListener('change', respectMotionPreference);
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  window.addEventListener('pagehide', stop);
  figure.querySelector('.walk-controls').hidden = false;
  figure.querySelector('.walk-notes').setAttribute('aria-live','polite');
  respectMotionPreference();
}
