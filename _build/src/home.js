/* Iterra Maps, new home page: the silent films. The opening film starts once the page has loaded; the four squares play while
   they are on screen. "Pause" stops them all and is remembered. Nothing plays for people who ask for less motion or save data. */
(() => {
"use strict";
const KEY = "iterra.motion", films = [...document.querySelectorAll("video[data-loop]")], btn = document.querySelector(".motion");
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches || !!(navigator.connection && navigator.connection.saveData);
let off = calm, seen = new Set();
try { const v = sessionStorage.getItem(KEY); if (v) off = v === "off"; } catch (e) {}
const dlg = document.getElementById("reel-player");
const play = v => {
  if (off || (dlg && dlg.open) || document.hidden) return;
  if (!v.src) { v.src = innerWidth < 700 && v.dataset.phone ? v.dataset.phone : v.dataset.loop; v.addEventListener("playing", () => v.classList.add("on"), { once: true }); }
  v.play().catch(() => {});
};
const sync = () => { films.forEach(v => seen.has(v) ? play(v) : v.pause()); if (off || (dlg && dlg.open)) films.forEach(v => v.pause()); };
const label = () => { if (!btn) return; btn.hidden = false; btn.querySelector("path").setAttribute("d", off ? "M3 1.5 13 7 3 12.5z" : "M2.5 1.5h3v11h-3zM8.5 1.5h3v11h-3z"); btn.setAttribute("aria-label", off ? "Play the moving maps" : "Pause the moving maps"); };
label();
if (btn) btn.addEventListener("click", () => { off = !off; try { sessionStorage.setItem(KEY, off ? "off" : "on"); } catch (e) {} label(); sync(); });
const begin = () => {
  const io = new IntersectionObserver(es => { es.forEach(e => e.intersectionRatio >= .4 || (e.isIntersecting && e.intersectionRect.height > innerHeight * .4) ? seen.add(e.target) : seen.delete(e.target)); sync(); }, { threshold: [0, .2, .4, .6] });
  films.forEach(v => io.observe(v));
};
if (document.readyState === "complete") begin(); else addEventListener("load", begin);
document.addEventListener("visibilitychange", sync);
if (dlg) new MutationObserver(sync).observe(dlg, { attributes: true, attributeFilter: ["open"] });

// the name of the map style on screen, in step with the opening video
const look = document.querySelector(".look b"), hero = document.querySelector(".hero-film video");
if (look && hero) {
  const L = JSON.parse(look.dataset.looks); let was = 0;
  hero.addEventListener("timeupdate", () => { let i = L.findIndex(x => x[0] > hero.currentTime) - 1; if (i < 0) i = L.length - 1; if (i === was || L[i][1] === look.textContent) { was = i; return; } was = i; look.textContent = L[i][1]; look.classList.remove("in"); void look.offsetWidth; look.classList.add("in"); });
}
// itinerary into video: start the drawn line or the page turn when it comes into view
const once = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { once.unobserve(e.target); e.target.dispatchEvent(new CustomEvent("seen")); } }), { threshold: .45 });
document.querySelectorAll(".wayA, .wayD").forEach(w => { w.addEventListener("seen", () => w.classList.add("go")); once.observe(w); });
document.querySelectorAll(".js-again").forEach(b => b.addEventListener("click", () => { const w = b.closest("section").querySelector(".wayD"); w.classList.remove("go"); void w.offsetWidth; w.classList.add("go"); }));
document.querySelectorAll(".wayB").forEach(w => {
  const inp = w.querySelector("input"), set = v => w.style.setProperty("--x", v + "%"); let mine = false;
  inp.addEventListener("input", () => { mine = true; set(inp.value); });
  w.addEventListener("seen", () => {   // one slow sweep shows that it moves
    if (calm) return; const t0 = performance.now(), from = 96, to = 34;
    const step = t => { if (mine) return; const k = Math.min(1, Math.max(0, (t - t0 - 500) / 1800)), z = k < .5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2; inp.value = from + (to - from) * z; set(inp.value); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step);
  }); once.observe(w);
});
document.querySelectorAll(".wayC").forEach(w => {
  const v = w.querySelector("video"), T = JSON.parse(w.dataset.days), li = [...w.querySelectorAll("li")];
  const show = t => { const d = t >= T[4] ? 0 : T.findIndex((x, i) => t < T[i + 1]); li.forEach((x, i) => { x.classList.toggle("is-on", i === d); x.style.setProperty("--p", i === d && t < T[4] ? ((t - T[i]) / (T[i + 1] - T[i])).toFixed(3) : 0); }); };
  v.addEventListener("timeupdate", () => show(v.currentTime));
  li.forEach((x, i) => x.firstElementChild.addEventListener("click", () => { off = false; label(); play(v); const go = () => { v.currentTime = T[i] + .25; show(v.currentTime); }; v.readyState ? go() : v.addEventListener("loadedmetadata", go, { once: true }); }));
});
})();
