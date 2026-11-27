// The resting frame is complete. Opt into motion only when the figure enters view.
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
if (!reducedMotion.matches && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      target.classList.add('in-view');
      observer.unobserve(target);
    }
  }, { threshold: 0.25 });
  document.querySelectorAll('.motion-study').forEach(figure => observer.observe(figure));
}
