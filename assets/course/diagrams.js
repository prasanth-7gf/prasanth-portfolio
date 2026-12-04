(() => {
  for (const figure of document.querySelectorAll('[data-course-diagram]')) {
    const steps = [...figure.querySelectorAll('[data-diagram-step]')];
    const glyphs = [...figure.querySelectorAll('[data-svg-step]')];
    const controls = figure.querySelector('[data-diagram-controls]');
    const caption = figure.querySelector('[data-diagram-caption]');
    const back = figure.querySelector('[data-diagram-back]');
    const next = figure.querySelector('[data-diagram-next]');
    let active = 0;

    function show() {
      steps.forEach((step, index) => {
        if (index === active) step.setAttribute('aria-current', 'step');
        else step.removeAttribute('aria-current');
      });
      glyphs.forEach((glyph, index) => glyph.classList.toggle('is-current', index === active));
      caption.textContent = `Step ${active + 1} of ${steps.length}. ${steps[active].querySelector('span').textContent}`;
      back.setAttribute('aria-disabled', String(active === 0));
      next.setAttribute('aria-disabled', String(active === steps.length - 1));
    }

    back.addEventListener('click', () => {
      if (active > 0) { active -= 1; show(); }
    });
    next.addEventListener('click', () => {
      if (active + 1 < steps.length) { active += 1; show(); }
    });
    show();
    controls.hidden = false;
  }
})();
