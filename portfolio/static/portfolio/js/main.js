(() => {
  const $ = (s) => document.querySelector(s);
  // Mobile menu
  const btn = $("#menuBtn"), nav = $("#navLinks");
  btn.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
  nav.addEventListener("click", (e) => { if (e.target.tagName === "A") nav.classList.remove("open"); });
  // View all projects
  const more = $("#moreProjects");
  if (more) more.addEventListener("click", () => {
    const shown = document.querySelector(".projects").classList.toggle("all");
    more.textContent = shown ? "Show Fewer" : "View All Projects";
  });
  // Chat
  const chat = $("#chat"), log = $("#chatLog"), input = $("#chatInput");
  if (!chat) return;
  const GREETING = "Hi! I can tell you about skills, projects, experience, or how to get in touch.";
  let history = [];
  const add = (role, text) => {
    const d = document.createElement("div");
    d.className = "msg " + role; d.textContent = text;
    log.appendChild(d); log.scrollTop = log.scrollHeight; return d;
  };
  const reset = () => { log.innerHTML = ""; history = []; add("ai", GREETING); };
  reset();
  const toggle = (open) => { chat.hidden = !open; $("#chatFab").classList.toggle("hide", open); if (open) input.focus(); };
  $("#chatFab").onclick = () => toggle(true);
  $("#chatClose").onclick = () => toggle(false);
  $("#chatClear").onclick = reset;
  async function send(text) {
    text = text.trim(); if (!text) return;
    add("user", text);
    const typing = add("ai typing", ""); typing.innerHTML = "<i></i><i></i><i></i>";
    let reply;
    try {
      const r = await fetch(window.CHAT_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": window.CSRF_TOKEN },
        body: JSON.stringify({ message: text, history }),
      });
      reply = (await r.json()).reply || "Sorry, something went wrong.";
    } catch { reply = "I couldn't reach the server. Please try again."; }
    typing.remove(); add("ai", reply);
    history.push({ role: "user", content: text }, { role: "assistant", content: reply });
  }
  $("#chatForm").addEventListener("submit", (e) => { e.preventDefault(); const v = input.value; input.value = ""; send(v); });
  document.querySelectorAll(".chips button").forEach((b) => b.addEventListener("click", () => send(b.textContent)));
})();
