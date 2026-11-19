// Sign-off form: one answer per .item, saved to this page's store as signoff/answers.
// The first mate reads that document; it may write signoff/status, shown at the top.
(function () {
  const items = [...document.querySelectorAll(".item")];
  const statusEls = [...document.querySelectorAll("[data-save-status]")];
  const counterEls = [...document.querySelectorAll("[data-counter]")];
  const overall = document.getElementById("overall-note");
  const sendBtn = document.getElementById("send");
  const mate = document.getElementById("mate-status");
  let db = null, sent = null, timer = null, loaded = false;

  items.forEach((it) => {
    const id = it.querySelector(".num").textContent.trim();
    it.dataset.id = id;
    const f = document.createElement("fieldset");
    f.className = "pick";
    f.innerHTML =
      '<legend>Your answer</legend><div class="choices">' +
      '<label><input type="radio" name="q' + id + '" id="q' + id + '-yes" value="yes"> Yes</label>' +
      '<label><input type="radio" name="q' + id + '" id="q' + id + '-no" value="no"> No</label>' +
      '<label><input type="radio" name="q' + id + '" id="q' + id + '-discuss" value="discuss"> Let’s discuss</label>' +
      '</div><textarea id="q' + id + '-note" rows="1" placeholder="Optional: what you’d change, or a question"></textarea>';
    it.querySelector(".body").appendChild(f);
  });

  function collect() {
    const answers = {};
    items.forEach((it) => {
      const id = it.dataset.id;
      const c = it.querySelector('input[name="q' + id + '"]:checked');
      answers[id] = { choice: c ? c.value : null, note: document.getElementById("q" + id + "-note").value.trim() };
    });
    return { answers, overall: overall ? overall.value.trim() : "" };
  }
  function answered(a) { return Object.values(a.answers).filter((x) => x.choice).length; }
  function setStatus(text, cls) { statusEls.forEach((el) => { el.textContent = text; el.className = "status" + (cls ? " " + cls : ""); }); }
  function refresh() {
    const a = collect(), n = answered(a);
    counterEls.forEach((el) => (el.textContent = n + " of " + items.length + " answered"));
    if (sendBtn) sendBtn.disabled = n < items.length;
  }
  function fill(d) {
    if (!d || !d.answers) return;
    items.forEach((it) => {
      const id = it.dataset.id, a = d.answers[id];
      if (!a) return;
      if (a.choice) { const r = document.getElementById("q" + id + "-" + a.choice); if (r) r.checked = true; }
      document.getElementById("q" + id + "-note").value = a.note || "";
    });
    if (overall) overall.value = d.overall || "";
  }
  async function save(submit) {
    const a = collect();
    const doc = { ...a, submitted: !!submit, submittedAt: submit ? new Date().toISOString() : null, updatedAt: new Date().toISOString() };
    if (!db) { setStatus("Can’t save here: this page has no store. Use “Copy answers” and paste them in chat.", "bad"); return; }
    try {
      await db.doc("signoff/answers").set(doc);
      if (submit) { sent = doc.submittedAt; setStatus("Sent to the first mate at " + new Date(sent).toLocaleTimeString() + ". Change anything and send again.", "ok"); }
      else setStatus(sent ? "Changed since you sent it. Press “Send to first mate” again." : "Draft saved. Press “Send to first mate” when you’re done.", sent ? "bad" : "");
      if (!submit) sent = null;
    } catch (e) {
      setStatus("Couldn’t save (" + ((e && (e.code || e.message)) || "error") + "). Try again, or use “Copy answers”.", "bad");
    }
  }
  function onChange() { refresh(); if (!loaded) return; clearTimeout(timer); timer = setTimeout(() => save(false), 700); }
  document.addEventListener("change", (e) => { if (e.target.matches(".pick input, textarea")) onChange(); });
  document.addEventListener("input", (e) => { if (e.target.matches("textarea")) onChange(); });

  document.querySelectorAll("[data-accept-recommended]").forEach((b) => b.addEventListener("click", () => {
    items.forEach((it) => { const r = document.getElementById("q" + it.dataset.id + "-yes"); if (r && !document.querySelector('input[name="q' + it.dataset.id + '"]:checked')) r.checked = true; });
    onChange();
  }));
  if (sendBtn) sendBtn.addEventListener("click", () => { clearTimeout(timer); save(true); });
  const copyBtn = document.getElementById("copy");
  if (copyBtn) copyBtn.addEventListener("click", async () => {
    const a = collect();
    const text = document.title + ": " + items.map((it) => { const x = a.answers[it.dataset.id]; return it.dataset.id + " " + (x.choice || "-") + (x.note ? " (" + x.note + ")" : ""); }).join("; ") + (a.overall ? ". Note: " + a.overall : "");
    try { await navigator.clipboard.writeText(text); setStatus("Copied. Paste it in chat.", "ok"); }
    catch { if (overall) { overall.value = text; overall.select(); } setStatus("Copy was blocked; the text is in the note box, selected.", "bad"); }
  });

  (async function init() {
    refresh();
    try {
      const c = window.claude;
      if (c && typeof c.use === "function") { const h = await c.use("db"); if (h && h.available !== false && typeof h.doc === "function") db = h; }
    } catch { db = null; }
    if (!db) { setStatus("This page can’t save here. Pick your answers, then use “Copy answers”.", "bad"); loaded = true; return; }
    try {
      const snap = await db.doc("signoff/answers").get();
      const d = snap && typeof snap.data === "function" ? snap.data() : null;
      if (d) { fill(d); if (d.submitted && d.submittedAt) { sent = d.submittedAt; setStatus("Sent to the first mate on " + new Date(sent).toLocaleString() + ".", "ok"); } else setStatus("Draft restored. Press “Send to first mate” when you’re done."); }
      else setStatus("Answers save as you go; the first mate reads them from this page.");
    } catch { setStatus("Answers save as you go; the first mate reads them from this page."); }
    try {
      const m = await db.doc("signoff/status").get();
      const md = m && typeof m.data === "function" ? m.data() : null;
      if (md && md.text && mate) { mate.hidden = false; mate.querySelector("[data-mate-text]").textContent = md.text; mate.querySelector("[data-mate-at]").textContent = md.at ? new Date(md.at).toLocaleString() : ""; }
    } catch {}
    loaded = true;
    refresh();
  })();
})();
