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
const label = () => { if (!btn) return; btn.hidden = false; btn.querySelector("span").textContent = off ? "Play the films" : "Pause"; btn.querySelector("path").setAttribute("d", off ? "M3 1.5 13 7 3 12.5z" : "M2.5 1.5h3v11h-3zM8.5 1.5h3v11h-3z"); btn.setAttribute("aria-label", off ? "Play the moving maps" : "Pause the moving maps"); };
label();
if (btn) btn.addEventListener("click", () => { off = !off; try { sessionStorage.setItem(KEY, off ? "off" : "on"); } catch (e) {} label(); sync(); });
const begin = () => {
  const io = new IntersectionObserver(es => { es.forEach(e => e.intersectionRatio >= .4 || (e.isIntersecting && e.intersectionRect.height > innerHeight * .4) ? seen.add(e.target) : seen.delete(e.target)); sync(); }, { threshold: [0, .2, .4, .6] });
  films.forEach(v => io.observe(v));
};
if (document.readyState === "complete") begin(); else addEventListener("load", begin);
document.addEventListener("visibilitychange", sync);
if (dlg) new MutationObserver(sync).observe(dlg, { attributes: true, attributeFilter: ["open"] });
})();
