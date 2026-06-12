/* Тренажёр · 11 класс — движок (vanilla JS, без сборки и бэкенда)
 *
 * Логика прохождения:
 *  - Вопросы предмета сортируются по темам и идут по порядку.
 *  - Всегда показывается первый ещё НЕ пройденный вопрос (remaining[0]).
 *  - Ответ оценивается сразу (верно/неверно).
 *  - Вопрос считается ПРОЙДЕННЫМ, только если на него ответили верно
 *    и НЕ открывали пояснение в этой попытке.
 *  - Если ответ неверный ИЛИ было открыто пояснение — вопрос повторяется
 *    сразу же ещё раз (остаётся в очереди).
 *  - Прогресс (множество пройденных id) хранится в localStorage по предмету.
 */

'use strict';

const LS_PREFIX = 'trainer11:progress:';
const $ = (sel, root = document) => root.querySelector(sel);

const state = {
  catalog: null,        // subjects.json
  subjectMeta: null,    // выбранный предмет из каталога
  data: null,           // загруженный JSON предмета
  ordered: [],          // все вопросы, отсортированные по темам
  topicTitle: {},       // id темы -> заголовок
  remaining: [],        // ещё не пройденные вопросы (в порядке тем)
  passed: new Set(),    // id пройденных
  current: null,        // текущий вопрос
  hintOpened: false,    // открывали ли пояснение в этой попытке
  answered: false,      // дан ли ответ в этой попытке
};

/* ---------- Утилиты ---------- */

function renderMath(el) {
  if (window.renderMathInElement) {
    try {
      window.renderMathInElement(el, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '$', right: '$', display: false },
          { left: '\\(', right: '\\)', display: false },
          { left: '\\[', right: '\\]', display: true },
        ],
        throwOnError: false,
      });
    } catch (e) { /* формулы отрисуются как текст */ }
  }
}

function setText(el, text) {
  el.textContent = text == null ? '' : String(text);
  renderMath(el);
}

function loadPassed(subjectId) {
  try {
    const raw = localStorage.getItem(LS_PREFIX + subjectId);
    return new Set(raw ? JSON.parse(raw) : []);
  } catch (e) { return new Set(); }
}

function savePassed(subjectId, set) {
  try {
    localStorage.setItem(LS_PREFIX + subjectId, JSON.stringify([...set]));
  } catch (e) { /* приватный режим — просто не сохраняем */ }
}

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/* ---------- Экраны ---------- */

function showScreen(id) {
  for (const s of document.querySelectorAll('.screen')) s.hidden = (s.id !== id);
  const onQuiz = id === 'screen-quiz';
  $('#home-btn').hidden = (id === 'screen-subjects');
  $('#reset-progress').hidden = !onQuiz;
}

/* ---------- Каталог предметов ---------- */

async function initCatalog() {
  const res = await fetch('data/subjects.json');
  state.catalog = await res.json();
  $('#app-title').textContent = '🎓 ' + (state.catalog.title || 'Тренажёр · 11 класс');
  renderSubjects();
}

function renderSubjects() {
  const grid = $('#subjects-grid');
  grid.innerHTML = '';
  for (const subj of state.catalog.subjects) {
    const passed = loadPassed(subj.id);
    const card = document.createElement('button');
    card.className = 'subject-card' + (subj.status !== 'ready' ? ' is-soon' : '');
    card.disabled = subj.status !== 'ready';

    const progressLine = (subj.status === 'ready' && passed.size > 0)
      ? `<span class="subject-progress">пройдено: ${passed.size}</span>`
      : (subj.status !== 'ready' ? '<span class="subject-soon">скоро</span>' : '');

    card.innerHTML = `
      <span class="subject-icon">${subj.icon || '📘'}</span>
      <span class="subject-name">${subj.name}</span>
      ${progressLine}
    `;
    card.addEventListener('click', () => openSubject(subj));
    grid.appendChild(card);
  }
}

/* ---------- Загрузка предмета ---------- */

async function openSubject(subjMeta) {
  state.subjectMeta = subjMeta;
  try {
    const res = await fetch(subjMeta.file);
    if (!res.ok) throw new Error('not found');
    state.data = await res.json();
  } catch (e) {
    alert('Не удалось загрузить предмет «' + subjMeta.name + '». Возможно, контент ещё готовится.');
    return;
  }

  // порядок тем
  const topics = state.data.topics || [];
  state.topicTitle = {};
  const topicOrder = {};
  topics.forEach((t, i) => { state.topicTitle[t.id] = t.title; topicOrder[t.id] = i; });

  // только вопросы с заполненным правильным ответом считаются готовыми
  const ready = (state.data.questions || []).filter(q => Number.isInteger(q.answer));
  state.ordered = ready.slice().sort((a, b) => {
    const ta = topicOrder[a.topic] ?? 999, tb = topicOrder[b.topic] ?? 999;
    return ta - tb;
  });

  state.passed = loadPassed(subjMeta.id);
  // отбрасываем устаревшие id, которых уже нет в данных
  const validIds = new Set(state.ordered.map(q => q.id));
  state.passed = new Set([...state.passed].filter(id => validIds.has(id)));

  rebuildRemaining();
  $('#app-title').textContent = (subjMeta.icon || '') + ' ' + subjMeta.name;
  showScreen('screen-quiz');
  nextQuestion();
}

function rebuildRemaining() {
  state.remaining = state.ordered.filter(q => !state.passed.has(q.id));
}

/* ---------- Прогресс ---------- */

function updateProgress() {
  const total = state.ordered.length;
  const done = state.passed.size;
  const pct = total ? Math.round((done / total) * 100) : 0;
  $('#progress-fill').style.width = pct + '%';
  $('#quiz-counter').textContent = `${done} / ${total}`;
}

/* ---------- Поток вопросов ---------- */

function nextQuestion() {
  rebuildRemaining();
  updateProgress();
  if (state.remaining.length === 0) { finishSubject(); return; }
  renderQuestion(state.remaining[0]);
}

function renderQuestion(q) {
  state.current = q;
  state.hintOpened = false;
  state.answered = false;

  $('#quiz-topic').textContent = state.topicTitle[q.topic] || 'Тема';
  setText($('#question-text'), q.question);

  // варианты ответов (перемешиваем, чтобы не запоминать позицию)
  const opts = $('#options');
  opts.innerHTML = '';
  const order = shuffle(q.options.map((text, idx) => ({ text, idx })));
  for (const o of order) {
    const btn = document.createElement('button');
    btn.className = 'option';
    btn.dataset.idx = o.idx;
    btn.innerHTML = `<span class="opt-text"></span>`;
    btn.querySelector('.opt-text').textContent = o.text;
    renderMath(btn);
    btn.addEventListener('click', () => onAnswer(o.idx, btn));
    opts.appendChild(btn);
  }

  // пояснение
  const hint = $('#hint');
  hint.open = false;
  setText($('#hint-body'), q.explanation || 'Пояснение для этого вопроса пока готовится.');

  // сброс UI
  const fb = $('#feedback');
  fb.hidden = true; fb.className = 'feedback';
  $('#next-btn').hidden = true;
  $('#retry-btn').hidden = true;
}

function onHintToggle() {
  if ($('#hint').open) state.hintOpened = true;
}

function onAnswer(idx, btn) {
  if (state.answered) return;
  state.answered = true;
  const q = state.current;
  const correctIdx = q.answer;
  const isCorrect = idx === correctIdx;

  // подсветка
  for (const b of document.querySelectorAll('.option')) {
    b.classList.add('disabled');
    const bi = Number(b.dataset.idx);
    if (bi === correctIdx) b.classList.add('correct');
    else if (b === btn) b.classList.add('wrong');
  }

  const fb = $('#feedback');
  fb.hidden = false;

  // Пройдено только если верно И пояснение не открывали
  if (isCorrect && !state.hintOpened) {
    fb.classList.add('ok');
    fb.textContent = '✅ Верно!';
    state.passed.add(q.id);
    savePassed(state.subjectMeta.id, state.passed);
    $('#next-btn').hidden = false;
    $('#next-btn').focus();
  } else {
    fb.classList.add('bad');
    if (!isCorrect) {
      fb.textContent = '❌ Неверно. Правильный ответ выделен зелёным. Этот вопрос повторится.';
    } else {
      fb.textContent = '✅ Ответ верный, но пояснение было открыто — закрепим, вопрос повторится.';
    }
    $('#retry-btn').hidden = false;
    $('#retry-btn').focus();
  }
  updateProgress();
}

function finishSubject() {
  showScreen('screen-done');
  $('#app-title').textContent = (state.subjectMeta.icon || '') + ' ' + state.subjectMeta.name;
  $('#done-text').textContent =
    `Ты верно ответил на все ${state.ordered.length} вопросов по предмету «${state.subjectMeta.name}» без подсказок. Отличная работа!`;
}

/* ---------- Кнопки ---------- */

function bindUI() {
  $('#home-btn').addEventListener('click', () => { showScreen('screen-subjects'); renderSubjects(); $('#app-title').textContent = '🎓 ' + (state.catalog.title || 'Тренажёр · 11 класс'); });
  $('#next-btn').addEventListener('click', nextQuestion);
  $('#retry-btn').addEventListener('click', () => renderQuestion(state.current));
  $('#hint').addEventListener('toggle', onHintToggle);

  $('#back-btn').addEventListener('click', () => { showScreen('screen-subjects'); renderSubjects(); $('#app-title').textContent = '🎓 ' + (state.catalog.title || 'Тренажёр · 11 класс'); });
  $('#restart-btn').addEventListener('click', () => {
    state.passed = new Set();
    savePassed(state.subjectMeta.id, state.passed);
    showScreen('screen-quiz');
    nextQuestion();
  });

  $('#reset-progress').addEventListener('click', () => {
    if (!state.subjectMeta) return;
    if (confirm('Сбросить прогресс по предмету «' + state.subjectMeta.name + '»?')) {
      state.passed = new Set();
      savePassed(state.subjectMeta.id, state.passed);
      nextQuestion();
    }
  });
}

/* ---------- Старт ---------- */

window.addEventListener('DOMContentLoaded', async () => {
  bindUI();
  showScreen('screen-subjects');
  try {
    await initCatalog();
  } catch (e) {
    $('#subjects-grid').innerHTML = '<p class="error">Не удалось загрузить список предметов.</p>';
  }
});
