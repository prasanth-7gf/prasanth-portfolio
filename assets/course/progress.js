(() => {
  const key = 'portfolio.kubernetes-course.v1';
  const empty = () => ({ started: [], completed: [], last: null, project: [], scores: { lesson: {}, level: {} } });
  const safeId = (id) => typeof id === 'string' && /^level-\d+(?:-[a-z0-9-]+)?$/.test(id);
  const safeProjectKey = (key) => typeof key === 'string' && /^[a-z][a-z0-9-]*$/.test(key);
  let canSave = true;

  function decode(raw) {
    const source = raw ? JSON.parse(raw) : null;
    const next = empty();
    if (!source || typeof source !== 'object') return next;
    for (const field of ['started', 'completed']) {
      if (Array.isArray(source[field])) next[field] = [...new Set(source[field].filter(safeId))];
    }
    next.last = safeId(source.last) ? source.last : null;
    if (Array.isArray(source.project)) next.project = [...new Set(source.project.filter(safeProjectKey))];
    for (const kind of ['lesson', 'level']) {
      for (const [id, score] of Object.entries(source.scores?.[kind] ?? {})) {
        if (safeId(id) && Number.isInteger(score?.correct) && Number.isInteger(score?.total)
          && score.total > 0 && score.correct >= 0 && score.correct <= score.total) {
          next.scores[kind][id] = { correct: score.correct, total: score.total };
        }
      }
    }
    return next;
  }

  function read() {
    try {
      const raw = localStorage.getItem(key);
      try { return decode(raw); } catch { return empty(); }
    } catch {
      canSave = false;
      return empty();
    }
  }

  let data = read();
  const notify = () => document.dispatchEvent(new Event('courseprogress'));

  function change(update) {
    if (canSave) data = read();
    update(data);
    if (canSave) {
      try { localStorage.setItem(key, JSON.stringify(data)); } catch { canSave = false; }
    }
    notify();
  }

  window.addEventListener('storage', (event) => {
    if (!canSave || (event.key !== key && event.key !== null)) return;
    data = read();
    notify();
  });

  window.courseProgress = {
    get stored() { return canSave; },
    get last() { return data.last; },
    status(id) {
      if (data.completed.includes(id)) return 'done';
      return data.started.includes(id) ? 'started' : 'new';
    },
    visit(id) {
      change((current) => {
        if (!current.started.includes(id)) current.started.push(id);
        current.last = id;
      });
    },
    complete(id) {
      if (this.status(id) === 'done') return;
      change((current) => {
        if (!current.started.includes(id)) current.started.push(id);
        if (!current.completed.includes(id)) current.completed.push(id);
        current.last = id;
      });
    },
    projectDone(id) { return data.project.includes(id); },
    setProjectItem(id, checked) {
      if (!safeProjectKey(id)) return;
      change((current) => {
        if (checked && !current.project.includes(id)) current.project.push(id);
        if (!checked) current.project = current.project.filter((key) => key !== id);
      });
    },
    score(kind, id) { return data.scores[kind][id]; },
    passed(id) {
      const score = this.score('level', id);
      return !!score && score.correct * 100 >= score.total * 70;
    },
    record(kind, id, correct, total) {
      change((current) => {
        const best = current.scores[kind][id];
        if (!best || correct * best.total >= best.correct * total) current.scores[kind][id] = { correct, total };
      });
    },
    reset() { change((current) => Object.assign(current, empty())); },
  };
})();
