(() => {
  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  for (const root of document.querySelectorAll('[data-quiz]')) {
    const select = (part) => root.querySelector(`[data-quiz-${part}]`);
    const questions = JSON.parse(select('questions').textContent);
    const body = select('body');
    const feedback = select('feedback');
    const hintBox = select('hint-box');
    const check = select('check');
    const next = select('next');
    const hint = select('hint');
    const retry = select('retry');
    const results = new Map();
    const kind = root.dataset.quizKind;
    const id = root.dataset.quizId;
    let queue = questions.map((_, index) => index);
    let position = 0;
    let answered = false;
    let order = [];

    function heading(text, focus) {
      const title = element('h3', text);
      title.tabIndex = -1;
      body.append(title);
      if (focus) title.focus();
    }

    function renderOrder(list, focusIndex, direction) {
      list.replaceChildren();
      order.forEach((step, index) => {
        const row = element('li');
        row.append(element('span', step));
        const actions = element('div', undefined, 'course-order-actions');
        for (const [label, offset] of [['Up', -1], ['Down', 1]]) {
          const button = element('button', label, 'course-button');
          button.type = 'button';
          button.setAttribute('aria-label', `Move ${step} ${label.toLowerCase()}`);
          button.dataset.move = String(offset);
          const target = index + offset;
          button.disabled = target < 0 || target >= order.length;
          button.addEventListener('click', () => {
            [order[index], order[target]] = [order[target], order[index]];
            renderOrder(list, target, offset);
          });
          actions.append(button);
        }
        row.append(actions);
        list.append(row);
      });
      if (focusIndex !== undefined) {
        const buttons = [...list.children[focusIndex].querySelectorAll('button')];
        (buttons.find((button) => Number(button.dataset.move) === direction && !button.disabled)
          ?? buttons.find((button) => !button.disabled))?.focus();
      }
    }

    function renderQuestion(focus = true) {
      const index = queue[position];
      const question = questions[index];
      answered = false;
      body.replaceChildren();
      feedback.textContent = '';
      feedback.removeAttribute('data-result');
      hintBox.hidden = true;
      hint.textContent = 'Show hint';
      hint.setAttribute('aria-expanded', 'false');
      hintBox.textContent = question.hint;
      check.hidden = false;
      hint.hidden = false;
      next.hidden = true;
      retry.hidden = true;
      heading(`Question ${index + 1} of ${questions.length}`, focus);

      if (question.type === 'order') {
        const list = element('ol', undefined, 'course-order');
        body.append(element('p', question.prompt),
          element('p', 'Use Up or Down to move each step.'), list);
        order = [...question.steps].reverse();
        renderOrder(list);
        return;
      }

      const choices = element('fieldset', undefined, 'course-choices');
      choices.append(element('legend', question.prompt));
      if (question.code) {
        const pre = element('pre');
        pre.tabIndex = 0;
        pre.setAttribute('role', 'region');
        pre.setAttribute('aria-label', 'Question code example');
        pre.append(element('code', question.code));
        choices.append(pre);
      }
      question.options.forEach((option, index) => {
        const label = element('label');
        const input = element('input');
        input.type = 'radio';
        input.name = `answer-${id}`;
        input.value = String(index);
        const text = element(question.type === 'command' ? 'code' : 'span', option.label);
        label.append(input, text);
        choices.append(label);
      });
      body.append(choices);
    }

    function finish() {
      const correct = [...results.values()].filter(Boolean).length;
      const passed = correct * 100 >= questions.length * 70;
      window.courseProgress.record(kind, id, correct, questions.length);
      body.replaceChildren();
      heading(`Score: ${correct} of ${questions.length}`, true);
      const percent = Math.round(correct * 100 / questions.length);
      let message = `${percent}%.`;
      if (kind === 'level') {
        const finalLevel = root.hasAttribute('data-quiz-final');
        const badge = finalLevel ? 'Final badge' : 'Next level badge';
        message += passed ? ` ${badge} unlocked.` : ` Reach 70% to unlock the ${badge.toLowerCase()}.`;
      }
      if (!window.courseProgress.stored) message += ' This browser could not save the score.';
      body.append(element('p', message));
      feedback.textContent = '';
      feedback.removeAttribute('data-result');
      check.hidden = true;
      hint.hidden = true;
      hintBox.hidden = true;
      next.hidden = true;
      retry.hidden = correct === questions.length;
    }

    hint.addEventListener('click', () => {
      hintBox.hidden = !hintBox.hidden;
      hint.textContent = hintBox.hidden ? 'Show hint' : 'Hide hint';
      hint.setAttribute('aria-expanded', String(!hintBox.hidden));
    });

    check.addEventListener('click', () => {
      if (answered) return;
      const index = queue[position];
      const question = questions[index];
      let correct;
      let selectedNote = '';
      if (question.type === 'order') {
        correct = question.steps.every((step, index) => order[index] === step);
      } else {
        const selected = body.querySelector('input:checked');
        if (!selected) {
          feedback.textContent = 'Pick one answer first.';
          body.querySelector('input')?.focus();
          return;
        }
        const option = Number(selected.value);
        correct = option === question.answer;
        if (!correct) selectedNote = question.options[option].feedback + ' ';
      }
      results.set(index, correct);
      answered = true;
      feedback.dataset.result = correct ? 'correct' : 'missed';
      feedback.textContent = (correct ? 'Correct. ' : 'Good try. ') + selectedNote + question.explanation;
      const details = element('details', undefined, 'course-answer-review');
      details.append(element('summary', question.type === 'order' ? 'See the correct order' : 'Review all choices'));
      const list = element(question.type === 'order' ? 'ol' : 'ul');
      if (question.type === 'order') {
        question.steps.forEach((step) => list.append(element('li', step)));
      } else {
        question.options.forEach((option, index) => {
          const text = `${index === question.answer ? 'Correct: ' : ''}${option.label} — ${option.feedback}`;
          list.append(element('li', text));
        });
      }
      details.append(list);
      body.append(details);
      body.querySelectorAll('input, button').forEach((control) => { control.disabled = true; });
      check.hidden = true;
      next.textContent = position === queue.length - 1 ? 'See my score' : 'Next question';
      next.hidden = false;
      next.focus();
    });

    next.addEventListener('click', () => {
      if (!answered) return;
      position += 1;
      if (position === queue.length) finish();
      else renderQuestion();
    });

    retry.addEventListener('click', () => {
      queue = questions.map((_, index) => index).filter((index) => !results.get(index));
      position = 0;
      renderQuestion();
    });

    select('actions').hidden = false;
    renderQuestion(false);
  }
})();
