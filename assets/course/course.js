(() => {
  const progress = window.courseProgress;
  const roots = [...document.querySelectorAll('[data-course-lesson]')];
  const levels = [...document.querySelectorAll('[data-course-level]')];
  const resume = document.querySelector('[data-course-resume]');
  const total = document.querySelector('[data-course-total]');
  const complete = document.querySelector('[data-course-complete]');
  const notice = document.querySelector('[data-course-notice]');
  const visit = document.querySelector('[data-course-visit]');
  const projectItems = [...document.querySelectorAll('[data-project-item]')];
  const summary = document.querySelector('[data-course-summary]');
  const criteria = summary ? JSON.parse(summary.querySelector('[data-summary-criteria]').textContent) : null;
  const storageNote = 'Progress is available on this page only. This browser blocked storage.';
  const statusText = { new: '○ Not started', started: '◐ In progress', done: '✓ Done' };
  const statusIcon = { new: '○', started: '◐', done: '✓' };

  function renderProgress() {
    for (const row of roots) {
      const status = progress.status(row.dataset.courseLesson);
      const label = row.querySelector('[data-course-status]');
      if (label) {
        label.textContent = statusText[status];
        label.dataset.state = status;
      }
      const tick = row.querySelector('[data-course-tick]');
      if (tick) tick.textContent = statusIcon[status];
    }
    let done = 0;
    levels.forEach((level) => {
      const bar = level.querySelector('[data-level-progress]');
      bar.value = [...level.querySelectorAll('[data-course-lesson]')].filter(
        (row) => progress.status(row.dataset.courseLesson) === 'done'
      ).length;
      done += bar.value;
      level.querySelector('[data-level-progress-label]').textContent = `${bar.value} of ${bar.max} complete`;
    });
    if (total) {
      total.value = done;
      document.querySelector('[data-course-total-label]').textContent = `${done} of ${total.max} complete`;
    }
    for (const element of document.querySelectorAll('[data-level-score]')) {
      const score = progress.score('level', element.dataset.levelScore);
      if (score) element.textContent = `Best: ${score.correct}/${score.total}`;
      else if (element.parentElement.querySelector('a')) element.textContent = 'No score yet';
      else element.textContent = '';
    }
    for (const element of document.querySelectorAll('[data-level-badge]')) {
      const passed = progress.passed(element.dataset.levelBadge);
      const final = element.hasAttribute('data-final-badge');
      element.textContent = final ? (passed ? '✓ Final badge unlocked' : 'Final badge locked')
        : (passed ? '✓ Badge unlocked' : 'Badge locked');
      element.dataset.state = passed ? 'done' : 'new';
    }
    if (resume) {
      const last = roots.find((row) => row.dataset.courseLesson === progress.last);
      const link = last?.querySelector('[data-course-lesson-link]');
      resume.href = link?.href ?? resume.dataset.first;
      resume.textContent = link ? 'Continue where you left off' : resume.dataset.startLabel;
    }
    if (complete) {
      const done = progress.status(complete.dataset.courseComplete) === 'done';
      complete.textContent = done ? '✓ Lesson complete' : 'Mark complete';
      complete.setAttribute('aria-disabled', String(done));
    }
    for (const item of projectItems) item.checked = progress.projectDone(item.dataset.projectItem);
    if (criteria) {
      const lessons = criteria.lessons.filter((id) => progress.status(id) === 'done').length;
      const tests = criteria.tests.filter((id) => progress.passed(id)).length;
      const project = criteria.project.filter((id) => progress.projectDone(id)).length;
      const finished = lessons === criteria.lessons.length && tests === criteria.tests.length
        && project === criteria.project.length;
      summary.querySelector('[data-summary-lessons]').textContent = `${lessons} of ${criteria.lessons.length} lessons complete`;
      summary.querySelector('[data-summary-tests]').textContent = `${tests} of ${criteria.tests.length} level tests passed`;
      summary.querySelector('[data-summary-project]').textContent = `${project} of ${criteria.project.length} project checks complete`;
      summary.querySelector('[data-summary-status]').textContent = finished ? 'Course complete. You ran the whole kitchen.'
        : 'Finish the lessons, pass the level tests, and check off the final project to complete the course.';
      summary.querySelector('[data-summary-print]').hidden = !finished;
    }
    if (notice && !progress.stored) notice.textContent = storageNote;
  }

  if (resume) {
    resume.dataset.first = resume.href;
    resume.dataset.startLabel = resume.textContent;
  }
  document.addEventListener('courseprogress', renderProgress);
  if (visit) progress.visit(visit.dataset.courseVisit);
  else renderProgress();

  if (complete) {
    complete.hidden = false;
    complete.addEventListener('click', () => {
      if (complete.getAttribute('aria-disabled') === 'true') return;
      progress.complete(complete.dataset.courseComplete);
      notice.textContent = progress.stored ? 'Lesson marked complete.' : 'Lesson marked complete for this visit. ' + storageNote;
    });
  }

  for (const item of projectItems) {
    item.disabled = false;
    item.addEventListener('change', () => progress.setProjectItem(item.dataset.projectItem, item.checked));
  }
  summary?.querySelector('[data-summary-print]').addEventListener('click', () => window.print());

  const reset = document.querySelector('[data-course-reset]');
  if (reset) {
    const summary = reset.querySelector('summary');
    const close = () => { reset.open = false; summary.focus(); };
    reset.hidden = false;
    reset.querySelector('[data-confirm-reset]').addEventListener('click', () => {
      progress.reset();
      close();
      notice.textContent = progress.stored ? 'Course progress cleared.' : 'Progress for this visit cleared. ' + storageNote;
    });
    reset.querySelector('[data-cancel-reset]').addEventListener('click', close);
  }

  const sidebar = document.querySelector('[data-course-sidebar]');
  if (sidebar) {
    const narrow = matchMedia('(max-width: 860px)');
    const adapt = () => { sidebar.open = !narrow.matches; };
    adapt();
    narrow.addEventListener('change', adapt);
  }

  const search = document.querySelector('[data-course-search]');
  if (search) {
    const status = document.querySelector('[data-course-search-status]');
    document.querySelector('[data-course-search-wrap]').hidden = false;
    search.addEventListener('input', () => {
      const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      let matches = 0;
      for (const level of levels) {
        const rows = [...level.querySelectorAll('[data-topic]')];
        let inLevel = 0;
        for (const row of rows) {
          const text = `${level.dataset.topic} ${row.dataset.topic}`.toLowerCase();
          row.hidden = terms.some((term) => !text.includes(term));
          if (!row.hidden) inLevel += 1;
        }
        level.hidden = inLevel === 0;
        matches += inLevel;
      }
      status.hidden = !terms.length;
      status.textContent = `${matches} matching ${matches === 1 ? 'lesson' : 'lessons'}`;
    });
  }
})();
