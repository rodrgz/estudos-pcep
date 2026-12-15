(() => {
  "use strict";

  const STORAGE_KEY = "pcep_study_v1";
  const DAY_MS = 86_400_000;
  const LEITNER_DAYS = { 1: 0, 2: 1, 3: 3, 4: 7, 5: 14 };
  const EXAM_WEIGHTS = { 1: 5, 2: 9, 3: 8, 4: 8 }; // 30 questions mirroring 18/29/25/28%
  const BLOCK_NAMES = {
    1: "Bloco 1 · Fundamentos (18%)",
    2: "Bloco 2 · Controle de fluxo (29%)",
    3: "Bloco 3 · Coleções (25%)",
    4: "Bloco 4 · Funções e exceções (28%)",
  };

  function loadState() {
    try {
      const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
      return {
        checks: parsed.checks || {},
        correctIds: Array.isArray(parsed.correctIds) ? parsed.correctIds : [],
        wrongIds: Array.isArray(parsed.wrongIds) ? parsed.wrongIds : [],
        srs: parsed.srs || {},
      };
    } catch {
      return { checks: {}, correctIds: [], wrongIds: [], srs: {} };
    }
  }

  function saveState(state) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // Ignore storage quota / private-mode restrictions gracefully
    }
  }

  function shuffle(items) {
    const arr = items.slice();
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [arr[i], arr[j]] = [arr[j], arr[i]];
    }
    return arr;
  }

  function arraysEqual(a, b) {
    if (a.length !== b.length) return false;
    const sa = a.slice().sort((x, y) => x - y);
    const sb = b.slice().sort((x, y) => x - y);
    return sa.every((v, i) => v === sb[i]);
  }

  function recordOutcome(state, questionId, isCorrect) {
    if (isCorrect) {
      if (!state.correctIds.includes(questionId)) state.correctIds.push(questionId);
      state.wrongIds = state.wrongIds.filter((id) => id !== questionId);
    } else {
      if (!state.wrongIds.includes(questionId)) state.wrongIds.push(questionId);
    }
    saveState(state);
  }

  // 1. Home dashboard stats
  function initHomeProgress() {
    const strip = document.getElementById("progresso");
    if (!strip) return;
    const state = loadState();
    const totalChecks = Number(strip.dataset.totalChecks || 0);
    const totalQuestions = Number(strip.dataset.totalQuestions || 0);
    const totalCards = Number(strip.dataset.totalCards || 0);

    const checkedCount = Object.values(state.checks).filter(Boolean).length;
    const now = Date.now();
    let dueCount = 0;
    for (let i = 1; i <= totalCards; i++) {
      const id = `fc-${String(i).padStart(2, "0")}`;
      const entry = state.srs[id];
      if (!entry || entry.due <= now) dueCount++;
    }

    const setStat = (key, text) => {
      const el = strip.querySelector(`[data-stat="${key}"]`);
      if (el) el.textContent = text;
    };
    setStat("checks", `${checkedCount} / ${totalChecks}`);
    setStat("questions", `${state.correctIds.length} / ${totalQuestions}`);
    setStat("errors", `${state.wrongIds.length} ${state.wrongIds.length === 1 ? "pendente" : "pendentes"}`);
    setStat("due", `${dueCount} hoje`);

    document.querySelectorAll("[data-block-progress]").forEach((el) => {
      const b = el.dataset.blockProgress;
      const total = Number(el.dataset.total || 0);
      const done = Object.entries(state.checks).filter(
        ([k, v]) => v && k.startsWith(`b${b}-`)
      ).length;
      el.textContent = `${done}/${total} checklist`;
    });
  }

  // 2. Interactive checklists + TOC filter on lesson pages
  function initLessonPage() {
    const checkboxes = document.querySelectorAll('input[type="checkbox"][data-check]');
    if (checkboxes.length) {
      const state = loadState();
      const meta = document.querySelector("[data-checklist-block]");
      const total = meta ? Number(meta.dataset.total || checkboxes.length) : checkboxes.length;

      const updateMeta = () => {
        const done = Array.from(checkboxes).filter((cb) => cb.checked).length;
        if (meta) {
          const strong = meta.querySelector("strong");
          if (strong) strong.textContent = `${done}/${total}`;
        }
      };

      checkboxes.forEach((cb) => {
        const key = cb.dataset.check;
        cb.checked = Boolean(state.checks[key]);
        cb.closest(".check-item")?.classList.toggle("checked", cb.checked);
        cb.addEventListener("change", () => {
          state.checks[key] = cb.checked;
          cb.closest(".check-item")?.classList.toggle("checked", cb.checked);
          saveState(state);
          updateMeta();
        });
      });
      updateMeta();
    }

    const tocFilter = document.getElementById("toc-filter");
    if (tocFilter) {
      const groups = document.querySelectorAll(".toc-group");
      tocFilter.addEventListener("input", () => {
        const q = tocFilter.value.trim().toLowerCase();
        groups.forEach((group) => {
          const h2 = group.querySelector(".toc-h2");
          const h2Match = !q || (h2?.textContent.toLowerCase().includes(q) ?? false);
          let anySub = false;
          group.querySelectorAll(".toc-sub li").forEach((li) => {
            const match = !q || h2Match || li.textContent.toLowerCase().includes(q);
            li.hidden = !match;
            if (match) anySub = true;
          });
          group.hidden = !(h2Match || anySub);
        });
      });
    }
  }

  // 3. Cheat sheet trap filter
  function initCheatSheet() {
    const trapList = document.getElementById("trap-list");
    if (!trapList) return;
    const buttons = document.querySelectorAll("[data-trap-filter]");
    const search = document.getElementById("trap-search");
    let activeBlock = "all";

    const applyFilter = () => {
      const q = (search?.value || "").trim().toLowerCase();
      trapList.querySelectorAll(".trap-item").forEach((item) => {
        const blockOk = activeBlock === "all" || item.dataset.block === activeBlock;
        const textOk = !q || item.textContent.toLowerCase().includes(q);
        item.hidden = !(blockOk && textOk);
      });
    };

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeBlock = btn.dataset.trapFilter || "all";
        buttons.forEach((b) => b.classList.toggle("active", b === btn));
        applyFilter();
      });
    });
    search?.addEventListener("input", applyFilter);
  }

  // 4. Quiz & Simulado PCEP-30-02 engine
  function initQuiz() {
    const dataEl = document.getElementById("questions-data");
    if (!dataEl) return;

    const allQuestions = JSON.parse(dataEl.textContent || "[]");
    const setupEl = document.getElementById("quiz-setup");
    const stageEl = document.getElementById("quiz-stage");
    const resultsEl = document.getElementById("quiz-results");
    const errorBadge = document.getElementById("error-count-badge");
    const errorBtn = document.getElementById("btn-errors-mode");

    let timerHandle = null;
    let session = null;

    const refreshErrorBadge = () => {
      const st = loadState();
      const count = st.wrongIds.length;
      if (errorBadge) errorBadge.textContent = String(count);
      if (errorBtn) errorBtn.disabled = count === 0;
    };

    const stopTimer = () => {
      if (timerHandle) {
        clearInterval(timerHandle);
        timerHandle = null;
      }
    };

    const formatTime = (sec) => {
      const m = Math.floor(Math.max(0, sec) / 60);
      const s = Math.max(0, sec) % 60;
      return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    };

    function pickExamQuestions() {
      const picked = [];
      for (const [blockStr, qty] of Object.entries(EXAM_WEIGHTS)) {
        const b = Number(blockStr);
        const pool = shuffle(allQuestions.filter((q) => q.block === b));
        picked.push(...pool.slice(0, qty));
      }
      return shuffle(picked);
    }

    function startSession(mode, blockNum = null) {
      stopTimer();
      const state = loadState();
      let pool = [];
      let title = "";
      let isExam = mode === "exam";

      if (mode === "exam") {
        pool = pickExamQuestions();
        title = "Simulado Oficial PCEP-30-02";
      } else if (mode === "interleaved") {
        pool = shuffle(allQuestions).slice(0, 15);
        title = "Treino Misto (Interleaving)";
      } else if (mode === "synthesis") {
        pool = shuffle(allQuestions.filter((q) => q.interleaved));
        title = "Questões Integradoras (Multi-bloco)";
      } else if (mode === "errors") {
        pool = shuffle(allQuestions.filter((q) => state.wrongIds.includes(q.id)));
        title = "Caderno de Erros";
      } else if (mode === "block" && blockNum) {
        pool = shuffle(allQuestions.filter((q) => q.block === blockNum));
        title = BLOCK_NAMES[blockNum] || `Bloco ${blockNum}`;
      }

      if (!pool.length) {
        refreshErrorBadge();
        return;
      }

      session = {
        mode,
        title,
        isExam,
        questions: pool,
        index: 0,
        answers: pool.map(() => []),
        checked: pool.map(() => false),
        flagged: pool.map(() => false),
        startedAt: Date.now(),
        remainingSec: isExam ? 40 * 60 : null,
      };

      setupEl.hidden = true;
      resultsEl.hidden = true;
      stageEl.hidden = false;

      if (isExam) {
        timerHandle = setInterval(() => {
          session.remainingSec -= 1;
          const timerEl = stageEl.querySelector(".quiz-timer");
          if (timerEl) {
            timerEl.textContent = formatTime(session.remainingSec);
            timerEl.classList.toggle("low", session.remainingSec <= 300);
          }
          if (session.remainingSec <= 0) {
            finishSession();
          }
        }, 1000);
      }

      renderQuestion();
    }

    function renderQuestion() {
      const q = session.questions[session.index];
      const chosen = session.answers[session.index];
      const isChecked = session.checked[session.index];
      const isMulti = q.type === "multi";
      const letters = ["A", "B", "C", "D", "E"];

      const mapDots = session.questions
        .map((item, idx) => {
          const cls = ["q-dot"];
          if (idx === session.index) cls.push("current");
          if (session.flagged[idx]) cls.push("flagged");
          else if (!session.isExam && session.checked[idx]) {
            cls.push(arraysEqual(session.answers[idx], item.answer) ? "correct" : "wrong");
          } else if (session.answers[idx].length) {
            cls.push("answered");
          }
          return `<button type="button" class="${cls.join(" ")}" data-goto="${idx}" aria-label="Questão ${idx + 1}">${idx + 1}</button>`;
        })
        .join("");

      const optionsHtml = q.optionsHtml
        .map((optHtml, idx) => {
          const selected = chosen.includes(idx);
          const cls = ["option-btn"];
          if (selected) cls.push("selected");
          if (!session.isExam && isChecked) {
            if (q.answer.includes(idx)) cls.push("is-correct");
            else if (selected) cls.push("is-wrong");
          }
          const disabled = !session.isExam && isChecked ? "disabled" : "";
          return `<button type="button" class="${cls.join(" ")}" data-opt="${idx}" ${disabled}>
            <span class="option-key">${letters[idx]}</span>
            <span class="option-text">${optHtml}</span>
          </button>`;
        })
        .join("");

      let feedbackHtml = "";
      if (!session.isExam && isChecked) {
        const ok = arraysEqual(chosen, q.answer);
        const correctLabels = q.answer.map((i) => letters[i]).join(" e ");
        feedbackHtml = `<div class="quiz-feedback ${ok ? "" : "wrong"}">
          <p><strong>${ok ? "Correto!" : `Incorreto — gabarito: ${correctLabels}.`}</strong></p>
          <p>${q.explanationHtml}</p>
        </div>`;
      }

      const timerMarkup = session.isExam
        ? `<span class="quiz-timer ${session.remainingSec <= 300 ? "low" : ""}">${formatTime(session.remainingSec)}</span>`
        : `<span class="weight-pill">Feedback imediato</span>`;

      const codeMarkup = q.codeHtml
        ? `<pre class="lang-python"><code class="language-python">${q.codeHtml}</code></pre>`
        : "";

      const primaryAction = !session.isExam && !isChecked
        ? `<button type="button" class="button" data-action="check" ${chosen.length === 0 ? "disabled" : ""}>Confirmar resposta</button>`
        : session.index + 1 < session.questions.length
          ? `<button type="button" class="button" data-action="next">Próxima →</button>`
          : `<button type="button" class="button" data-action="finish">Ver resultado final</button>`;

      const finishEarly = session.isExam
        ? `<button type="button" class="button button-secondary" data-action="finish">Finalizar simulado</button>`
        : `<button type="button" class="button button-secondary" data-action="quit">Trocar modo</button>`;

      stageEl.innerHTML = `
        <div class="quiz-bar">
          <div>
            <strong>${session.title}</strong> · Questão ${session.index + 1} de ${session.questions.length}
          </div>
          <div style="display:flex;gap:.5rem;align-items:center;">
            ${timerMarkup}
            <button type="button" class="chip ${session.flagged[session.index] ? "active" : ""}" data-action="flag">
              ${session.flagged[session.index] ? "Marcada p/ revisar" : "Marcar revisão"}
            </button>
          </div>
        </div>

        <div class="quiz-map" aria-label="Mapa de questões">${mapDots}</div>

        <div class="question-meta">
          <span class="weight-pill">Bloco ${q.block} · Obj. ${q.objective}</span>
          ${isMulti ? `<span class="weight-pill">Múltipla seleção (${q.answer.length} opções)</span>` : ""}
          ${q.interleaved ? `<span class="weight-pill">Integradora</span>` : ""}
        </div>

        <p class="question-prompt">${q.promptHtml}</p>
        ${codeMarkup}
        <div class="options-list">${optionsHtml}</div>
        ${feedbackHtml}

        <div class="quiz-actions">
          <div style="display:flex;gap:.5rem;flex-wrap:wrap;">
            <button type="button" class="button button-secondary" data-action="prev" ${session.index === 0 ? "disabled" : ""}>← Anterior</button>
            ${finishEarly}
          </div>
          ${primaryAction}
        </div>
      `;

      stageEl.querySelectorAll("[data-goto]").forEach((btn) => {
        btn.addEventListener("click", () => {
          session.index = Number(btn.dataset.goto);
          renderQuestion();
        });
      });

      stageEl.querySelectorAll("[data-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const idx = Number(btn.dataset.opt);
          const cur = session.answers[session.index];
          if (isMulti) {
            if (cur.includes(idx)) {
              session.answers[session.index] = cur.filter((x) => x !== idx);
            } else {
              session.answers[session.index] = [...cur, idx];
            }
          } else {
            session.answers[session.index] = [idx];
          }
          renderQuestion();
        });
      });

      stageEl.querySelector("[data-action='flag']")?.addEventListener("click", () => {
        session.flagged[session.index] = !session.flagged[session.index];
        renderQuestion();
      });

      stageEl.querySelector("[data-action='check']")?.addEventListener("click", () => {
        const cur = session.answers[session.index];
        if (!cur.length) return;
        session.checked[session.index] = true;
        const state = loadState();
        recordOutcome(state, q.id, arraysEqual(cur, q.answer));
        renderQuestion();
      });

      stageEl.querySelector("[data-action='prev']")?.addEventListener("click", () => {
        if (session.index > 0) {
          session.index -= 1;
          renderQuestion();
        }
      });

      stageEl.querySelector("[data-action='next']")?.addEventListener("click", () => {
        if (session.index + 1 < session.questions.length) {
          session.index += 1;
          renderQuestion();
        }
      });

      stageEl.querySelector("[data-action='finish']")?.addEventListener("click", finishSession);
      stageEl.querySelector("[data-action='quit']")?.addEventListener("click", returnToSetup);
    }

    function returnToSetup() {
      stopTimer();
      stageEl.hidden = true;
      resultsEl.hidden = true;
      setupEl.hidden = false;
      refreshErrorBadge();
    }

    function finishSession() {
      stopTimer();
      const state = loadState();
      const letters = ["A", "B", "C", "D", "E"];
      let totalCorrect = 0;
      const byBlock = { 1: [0, 0], 2: [0, 0], 3: [0, 0], 4: [0, 0] };
      const missedInSession = [];

      session.questions.forEach((q, idx) => {
        const chosen = session.answers[idx];
        const ok = arraysEqual(chosen, q.answer);
        byBlock[q.block][1] += 1;
        if (ok) {
          totalCorrect += 1;
          byBlock[q.block][0] += 1;
        } else {
          missedInSession.push(q);
        }
        if (session.isExam || !session.checked[idx]) {
          recordOutcome(state, q.id, ok);
        }
      });

      const pct = Math.round((totalCorrect / session.questions.length) * 100);
      const passed = pct >= 70;
      const elapsedSec = Math.round((Date.now() - session.startedAt) / 1000);

      const barsHtml = [1, 2, 3, 4]
        .filter((b) => byBlock[b][1] > 0)
        .map((b) => {
          const [hit, tot] = byBlock[b];
          const bp = Math.round((hit / tot) * 100);
          return `<div class="score-row">
            <span>${BLOCK_NAMES[b]}</span>
            <div class="bar-track"><div class="bar-fill ${bp < 70 ? "low" : ""}" style="width:${bp}%"></div></div>
            <strong>${hit}/${tot} (${bp}%)</strong>
          </div>`;
        })
        .join("");

      const reviewHtml = session.questions
        .map((q, idx) => {
          const chosen = session.answers[idx];
          const ok = arraysEqual(chosen, q.answer);
          const yourTxt = chosen.length ? chosen.map((i) => letters[i]).join(", ") : "Sem resposta";
          const ansTxt = q.answer.map((i) => letters[i]).join(", ");
          const codeHtml = q.codeHtml
            ? `<pre class="lang-python"><code class="language-python">${q.codeHtml}</code></pre>`
            : "";
          return `<article class="review-item ${ok ? "review-ok" : "review-wrong"}">
            <div class="question-meta">
              <span class="weight-pill">Q${idx + 1} · Bloco ${q.block} (${q.objective})</span>
              <strong>${ok ? "Correta" : `Errou (sua: ${yourTxt} · gabarito: ${ansTxt})`}</strong>
            </div>
            <p>${q.promptHtml}</p>
            ${codeHtml}
            <p><strong>Explicação:</strong> ${q.explanationHtml}</p>
          </article>`;
        })
        .join("");

      stageEl.hidden = true;
      resultsEl.hidden = false;
      resultsEl.innerHTML = `
        <div class="result-banner ${passed ? "" : "fail"}">
          <p class="label">${session.title}</p>
          <h2>${totalCorrect}/${session.questions.length} acertos (${pct}%) — ${passed ? "Acima da nota de corte (70%)!" : "Abaixo do corte (70%) — revise os pontos fracos"}</h2>
          <p style="margin:0;">Tempo total: <strong>${formatTime(elapsedSec)}</strong> · ${missedInSession.length} ${missedInSession.length === 1 ? "erro salvo" : "erros salvos"} no Caderno de Erros.</p>
        </div>

        <h3>Desempenho por bloco</h3>
        <div class="score-bars">${barsHtml}</div>

        <div class="hero-actions" style="margin-bottom:1.5rem;">
          <button type="button" class="button" id="btn-retry-mode">Nova sessão neste modo</button>
          ${missedInSession.length ? `<button type="button" class="button button-secondary" id="btn-review-missed">Praticar os ${missedInSession.length} erros agora</button>` : ""}
          <button type="button" class="button button-secondary" id="btn-back-setup">Voltar aos modos</button>
        </div>

        <h3>Revisão comentada</h3>
        ${reviewHtml}
      `;

      resultsEl.querySelector("#btn-retry-mode")?.addEventListener("click", () => {
        startSession(session.mode, session.mode === "block" ? session.questions[0].block : null);
      });
      resultsEl.querySelector("#btn-review-missed")?.addEventListener("click", () => {
        startSession("errors");
      });
      resultsEl.querySelector("#btn-back-setup")?.addEventListener("click", returnToSetup);
      refreshErrorBadge();
    }

    setupEl.querySelectorAll("[data-start-mode]").forEach((btn) => {
      btn.addEventListener("click", () => startSession(btn.dataset.startMode));
    });
    setupEl.querySelectorAll("[data-start-block]").forEach((btn) => {
      btn.addEventListener("click", () => startSession("block", Number(btn.dataset.startBlock)));
    });

    refreshErrorBadge();

    // Auto-start if navigated from a block page (?modo=bloco&bloco=2)
    const params = new URLSearchParams(window.location.search);
    const modo = params.get("modo");
    const bloco = Number(params.get("bloco") || 0);
    if (modo === "bloco" && bloco >= 1 && bloco <= 4) {
      startSession("block", bloco);
    } else if (modo === "simulado") {
      startSession("exam");
    }
  }

  // 5. Flashcards Leitner SRS engine
  function initFlashcards() {
    const dataEl = document.getElementById("flashcards-data");
    if (!dataEl) return;

    const allCards = JSON.parse(dataEl.textContent || "[]");
    const stageEl = document.getElementById("srs-stage");
    const boxesEl = document.getElementById("srs-boxes");
    const filterButtons = document.querySelectorAll("[data-srs-filter]");

    let activeFilter = "due";
    let queue = [];
    let flipped = false;
    let reviewedThisSession = 0;

    function getCardMeta(state, id) {
      return state.srs[id] || { box: 1, due: 0 };
    }

    function renderBoxes(state) {
      const counts = { 1: 0, 2: 0, 3: 0, 4: 0, 5: 0 };
      allCards.forEach((c) => {
        const box = getCardMeta(state, c.id).box;
        counts[box] = (counts[box] || 0) + 1;
      });
      boxesEl.innerHTML = [1, 2, 3, 4, 5]
        .map((b) => `<span class="box-pill">Caixa ${b}: ${counts[b]}</span>`)
        .join("");
    }

    function buildQueue() {
      const state = loadState();
      const now = Date.now();
      let pool = allCards;
      if (activeFilter === "due") {
        pool = allCards.filter((c) => getCardMeta(state, c.id).due <= now);
      } else if (["1", "2", "3", "4"].includes(activeFilter)) {
        const b = Number(activeFilter);
        pool = allCards.filter((c) => c.block === b);
      }
      queue = shuffle(pool);
      flipped = false;
      renderBoxes(state);
      renderCard();
    }

    function rateCurrent(rating) {
      if (!queue.length || !flipped) return;
      const card = queue.shift();
      const state = loadState();
      const cur = getCardMeta(state, card.id);
      let nextBox = cur.box;
      let delayMs = 0;

      if (rating === 1) {
        nextBox = 1;
        delayMs = 0;
        // Re-insert soon in current session for immediate retrieval practice
        const reinsertAt = Math.min(2, queue.length);
        queue.splice(reinsertAt, 0, card);
      } else if (rating === 2) {
        nextBox = Math.max(1, cur.box - 1);
        delayMs = Math.max(1, LEITNER_DAYS[nextBox]) * DAY_MS * 0.5;
      } else if (rating === 3) {
        nextBox = Math.min(5, cur.box + 1);
        delayMs = LEITNER_DAYS[nextBox] * DAY_MS;
      } else if (rating === 4) {
        nextBox = Math.min(5, cur.box + 2);
        delayMs = LEITNER_DAYS[nextBox] * DAY_MS;
      }

      state.srs[card.id] = { box: nextBox, due: Date.now() + delayMs };
      saveState(state);
      reviewedThisSession += 1;
      flipped = false;
      renderBoxes(state);
      renderCard();
    }

    function renderCard() {
      const state = loadState();
      if (!queue.length) {
        stageEl.innerHTML = `<div class="flashcard" style="text-align:center;">
          <p class="label">Sessão concluída</p>
          <h2 style="margin:.4rem 0 .6rem;">Nenhum card pendente neste filtro!</h2>
          <p style="color:var(--muted);">Você revisou <strong>${reviewedThisSession}</strong> cards nesta sessão. Volte amanhã para a próxima repetição espaçada ou revise todos os cards agora.</p>
          <div class="hero-actions" style="justify-content:center;">
            <button type="button" class="button" id="srs-study-all">Revisar todos os ${allCards.length} cards</button>
            <button type="button" class="button button-secondary" id="srs-reset">Zerar progresso SRS</button>
          </div>
        </div>`;
        stageEl.querySelector("#srs-study-all")?.addEventListener("click", () => {
          activeFilter = "all";
          filterButtons.forEach((b) => b.classList.toggle("active", b.dataset.srsFilter === "all"));
          buildQueue();
        });
        stageEl.querySelector("#srs-reset")?.addEventListener("click", () => {
          const st = loadState();
          st.srs = {};
          saveState(st);
          reviewedThisSession = 0;
          activeFilter = "due";
          filterButtons.forEach((b) => b.classList.toggle("active", b.dataset.srsFilter === "due"));
          buildQueue();
        });
        return;
      }

      const card = queue[0];
      const meta = getCardMeta(state, card.id);
      stageEl.innerHTML = `<div class="flashcard">
        <div class="flashcard-meta">
          <span><strong>Bloco ${card.block}</strong> · #${card.tag} · Caixa ${meta.box}/5</span>
          <span>Restantes: ${queue.length}</span>
        </div>
        <div class="flashcard-front">${card.frontHtml}</div>
        ${
          flipped
            ? `<div class="flashcard-back">${card.backHtml}</div>
               <div class="srs-actions">
                 <button type="button" class="rate-btn rate-again" data-rate="1">1 · Errei<small>rever agora</small></button>
                 <button type="button" class="rate-btn rate-hard" data-rate="2">2 · Difícil<small>revisão curta</small></button>
                 <button type="button" class="rate-btn" data-rate="3">3 · Bom<small>caixa ${Math.min(5, meta.box + 1)}</small></button>
                 <button type="button" class="rate-btn" data-rate="4">4 · Fácil<small>caixa ${Math.min(5, meta.box + 2)}</small></button>
               </div>`
            : `<button type="button" class="button" id="srs-flip">Mostrar resposta (Espaço)</button>`
        }
      </div>`;

      stageEl.querySelector("#srs-flip")?.addEventListener("click", () => {
        flipped = true;
        renderCard();
      });
      stageEl.querySelectorAll("[data-rate]").forEach((btn) => {
        btn.addEventListener("click", () => rateCurrent(Number(btn.dataset.rate)));
      });
    }

    filterButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeFilter = btn.dataset.srsFilter || "due";
        filterButtons.forEach((b) => b.classList.toggle("active", b === btn));
        buildQueue();
      });
    });

    document.addEventListener("keydown", (ev) => {
      if (ev.target && ["INPUT", "TEXTAREA"].includes(ev.target.tagName)) return;
      if (ev.code === "Space" && !flipped && queue.length) {
        ev.preventDefault();
        flipped = true;
        renderCard();
      } else if (flipped && ["1", "2", "3", "4"].includes(ev.key)) {
        ev.preventDefault();
        rateCurrent(Number(ev.key));
      }
    });

    const params = new URLSearchParams(window.location.search);
    const bloco = params.get("bloco");
    if (bloco && ["1", "2", "3", "4"].includes(bloco)) {
      activeFilter = bloco;
      filterButtons.forEach((b) => b.classList.toggle("active", b.dataset.srsFilter === bloco));
    }

    buildQueue();
  }

  initHomeProgress();
  initLessonPage();
  initCheatSheet();
  initQuiz();
  initFlashcards();
})();
