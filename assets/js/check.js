// Lightweight checker: runs regex-based assertions over textarea code
// Each task page registers its own checks via window.HELFT_CHECKS = [...]

(function () {
  function normalize(code) {
    return code
      .replace(/\/\/.*$/gm, "")          // line comments
      .replace(/\/\*[\s\S]*?\*\//g, "")  // block comments
      .replace(/\s+/g, " ")
      .trim();
  }

  function runChecks(code, checks) {
    const norm = normalize(code);
    const results = [];
    let earned = 0;
    let total = 0;
    for (const c of checks) {
      total += c.points;
      let pass;
      if (c.regex instanceof RegExp) pass = c.regex.test(norm);
      else if (typeof c.test === "function") pass = c.test(code, norm);
      else pass = false;
      if (pass) earned += c.points;
      results.push({ ok: pass, label: c.label, points: c.points });
    }
    return { earned, total, results };
  }

  function render(target, { earned, total, results }) {
    const pct = total ? earned / total : 0;
    const cls = pct >= 0.9 ? "ok" : pct >= 0.5 ? "warn" : "fail";
    let html = `<div><strong>Punkte: ${earned.toFixed(2)} / ${total.toFixed(2)}</strong></div>\n`;
    for (const r of results) {
      const icon = r.ok ? "✅" : "❌";
      html += `${icon}  ${r.label} <span class="points-pill">${r.points}</span>\n`;
    }
    target.className = "feedback " + cls;
    target.textContent = "";
    target.insertAdjacentHTML("beforeend", html);
  }

  window.HelftAlina = {
    bind(textareaId, buttonId, feedbackId, resetId) {
      const ta = document.getElementById(textareaId);
      const btn = document.getElementById(buttonId);
      const fb = document.getElementById(feedbackId);
      const rs = resetId ? document.getElementById(resetId) : null;
      const initial = ta.value;
      btn.addEventListener("click", () => {
        const checks = window.HELFT_CHECKS || [];
        render(fb, runChecks(ta.value, checks));
      });
      if (rs) rs.addEventListener("click", () => { ta.value = initial; fb.textContent = ""; fb.className = "feedback"; });
      // Tab insert
      ta.addEventListener("keydown", (e) => {
        if (e.key === "Tab") {
          e.preventDefault();
          const s = ta.selectionStart, en = ta.selectionEnd;
          ta.value = ta.value.slice(0, s) + "    " + ta.value.slice(en);
          ta.selectionStart = ta.selectionEnd = s + 4;
        }
      });
    }
  };
})();
