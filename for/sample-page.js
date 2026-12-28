/* Iterra Maps — client sample pages (for/<client>/index.html)
   Each client folder has an index.html with a window.SAMPLE settings block, plus its video and image files.
   This script builds the page from those settings, so improvements here reach every sample page at once. */
(function () {
  const S = Object.assign({
    company: "your company", firstName: "", tour: "your tour", intro: "", accent: "#0b7a75", logo: "", media: "",
    videos: [], offer: "", from: "Patrick", email: "hello@iterramaps.com",
    mode: "feedback",   // "feedback": ask for their opinion (no prices); "sale": show the offer and pricing; "review": a paid first version (approve or ask for changes; web-quality copies only)
    note: "",         // feedback mode: text above the feedback button ("" = standard text)
    look: "",         // name of the main look, e.g. "Relief, in your colors"
    alt: null,        // optional second look for contrast: { name: "Midnight", videos: [ one widescreen video ] }
  }, window.SAMPLE || {});
  S.note = S.note || (S.mode === "review" || S.mode === "showcase" ? "" : "We’re getting Iterra Maps ready for the 2027 season and asking a few tour operators for honest feedback first. The video is yours to keep and use, whatever you think of it.");
  // what a finished video includes: sales wording only on "sale" pages
  const showcase = S.mode === "showcase"; // a finished client video shown to people the client introduced: no downloads, an offer of a free sample
  const review = S.mode === "review", delivered = review && !!S.delivered; // delivered: paid in full, with download buttons for the finished files
  S.includes = S.includes || (review ? [] : S.mode === "sale" ? [
    "Every stop on the itinerary, on the real roads, trails and sea crossings",
    "Your logo and route colors",
    "Widescreen, vertical and square versions, up to 4K",
    "One round of changes",
    "First version within 5 business days",
  ] : [
    "Every stop on the itinerary, on the real roads, trails and sea crossings",
    "Your logo and route colors",
    "Widescreen, vertical and square versions, up to 4K",
    "Stop names, and an elevation profile for hilly routes",
    "Your corrections, so the route matches the tour exactly",
  ]);

  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const slug = s => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const ratio = a => { const [w, h] = String(a || "16:9").split(":").map(Number); return w > 0 && h > 0 ? w / h : 16 / 9; };
  const DL = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v8m0 0L4.5 6.5M8 10l3.5-3.5M2.5 13.5h11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const FS = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 6V2h4M10 2h4v4M14 10v4h-4M6 14H2v-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const SWAP = '<svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3l4 4-4 4"/><path d="M3 7h18"/><path d="M7 21l-4-4 4-4"/><path d="M21 17H3"/></svg>';
  const ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const STAR = '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.9 7.5.6-5.7 4.9 1.8 7.3L12 17.8 5.4 21.7l1.8-7.3L1.5 9.5 9 8.9z" fill="currentColor"/></svg>';
  const PEN = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>';
  const MAIL = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 3.5h12v9H2zM2.5 4l5.5 4.5L13.5 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
  const LOGO = '<svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="27" fill="none" stroke="#0e1b24" stroke-width="3"/><ellipse cx="32" cy="32" rx="12" ry="27" fill="none" stroke="#0e1b24" stroke-opacity=".28" stroke-width="2.5"/><path d="M5 32H59" stroke="#0e1b24" stroke-opacity=".28" stroke-width="2.5"/><path d="M11 46C22 50 30 30 38 28C46 26 46 18 50 14" fill="none" stroke="#ff5a36" stroke-width="5.5" stroke-linecap="round"/><circle cx="11" cy="46" r="4.5" fill="#0e1b24"/><circle cx="50" cy="14" r="5.5" fill="#fff" stroke="#0e1b24" stroke-width="3.5"/></svg>';

  // cookie choice and Google Analytics (does nothing until an ID is set in consent.js)
  if (!document.querySelector('script[src$="consent.js"]')) {
    const ck = document.createElement("script"); ck.src = "../../consent.js"; ck.defer = true; document.head.appendChild(ck);
  }

  document.documentElement.style.setProperty("--client", S.accent || "#0b7a75");

  const greeting = S.firstName ? `Hi ${esc(S.firstName)}, here’s ` : "Here’s ";
  const intro = S.intro ? esc(S.intro)
    : `We’ve turned ${esc(S.tour)} into a short animated route map, following your stops on the real roads and trails. Watch it below, download it, and share it with your team.`;
  const client = S.logo
    ? `<img class="sp-logo" src="${esc(S.logo)}" alt="${esc(S.company)}">`
    : `<strong class="sp-client-name">${esc(S.company)}</strong>`;

  const feedback = S.mode !== "sale" && !review && !showcase;
  const subject = review ? `Approved: ${S.tour}` : feedback ? `Feedback: ${S.tour} (${S.company})` : S.ask ? `Route videos for ${S.company}` : `Full reel: ${S.tour} (${S.company})`;
  const body = feedback ? `Hi ${S.from},\n\nThanks for the sample. Here's what we think:\n\n`
    : S.ask ? `Hi ${S.from},\n\nThanks for the samples. We'd like to talk about videos for ${S.tour}.\n\n` : `Hi ${S.from},\n\nThanks for the sample. We'd like to talk about the full reel for ${S.tour}.\n\n`;
  const mailto = `mailto:${S.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(review ? `Hi ${S.from},\n\nThe video looks good. Please go ahead and finish it.\n\n` : body)}`;
  const changesMail = `mailto:${S.email}?subject=${encodeURIComponent(`Changes: ${S.tour}`)}&body=${encodeURIComponent(`Hi ${S.from},\n\nHere's what we'd like changed:\n\n- \n`)}`;
  // feedback form on the main site, with this prospect's details filled in
  const formUrl = "../../feedback.html?" + new URLSearchParams({ company: S.company, tour: S.tour, page: location.href.split(/[?#]/)[0] });
  const cta = showcase ? `
        <h2>Would you like one for your event?</h2>
        <p>${esc(S.note || "Send us a link to your route or itinerary, and we’ll make a free sample of one day, usually within two or three business days, with no cost or obligation.")}</p>
        <div class="sp-buttons"><a class="btn btn-primary" href="mailto:${esc(S.email)}?subject=${encodeURIComponent("Free sample, please")}&body=${encodeURIComponent(`Hi ${S.from},\n\nHere's a link to our route or itinerary:\n\n`)}">${MAIL}Ask for a free sample</a></div>` : delivered ? `
        <h2>Thank you!</h2>
        <p>${esc(S.note || "Your videos are ready to download above. If you have any questions, or want another route made, just reply to our email.")}</p>
        <div class="sp-buttons"><a class="btn btn-primary" href="mailto:${esc(S.email)}">${MAIL}Email us</a></div>` : review ? `
        <h2>Happy with it?</h2>
        <p>${esc(S.note || "If it’s right, tell us and we’ll send the invoice for the second half, then the full-quality files as soon as it’s paid. If anything should change, tell us what: one round of changes is included.")}</p>
        <div class="sp-buttons">
          <a class="btn btn-primary" href="${esc(mailto)}">${MAIL}It’s good, finish it</a>
          <a class="btn btn-outline" href="${esc(changesMail)}">${PEN}Ask for changes</a>
        </div>` : feedback ? `
        <h2>What do you think?</h2>
        <p>${esc(S.note)}</p>
        <div class="sp-buttons">
          <a class="btn btn-primary" href="${esc(formUrl)}">Give us your feedback <span class="sp-time">(2 minutes)</span></a>
          <a class="btn btn-outline" href="${esc(mailto)}">${MAIL}Reply by email</a>
        </div>` : `
        <h2>Like it?</h2>
        ${S.offer ? `<p>${esc(S.offer)}</p>` : ""}
        <div class="sp-buttons">
          <a class="btn btn-primary" href="${esc(mailto)}">${MAIL}${esc(S.ask || "Email us about the full reel")}</a>
          <a class="btn btn-outline" href="/pricing/">See pricing</a>
        </div>`;

  // video files live on R2 (media.iterramaps.com); a plain file name is looked up in S.media
  const videoUrl = src => /^https?:\/\//.test(src) || !S.media ? src : S.media.replace(/\/?$/, "/") + src;
  const prep = list => (list || []).filter(v => v && v.src).map(v => Object.assign({}, v, { src: videoUrl(v.src), web: v.web ? videoUrl(v.web) : "" }));
  let vi = 0; // one running number for every video on the page
  // kind: "main" (full width), "phone" (vertical, in a phone frame), "post" (square, as a feed post), "alt" (second look), "plain"
  const fig = (v, kind = "plain") => {
    const i = vi++, r = ratio(v.aspect), tall = r < 1;
    const file = v.file || `${slug(S.company) || "iterra"}-${slug(S.tour) || "sample"}-${String(v.aspect || "16:9").replace(":", "x")}.mp4`;
    const label = v.label && kind !== "phone" && kind !== "post" ? `<span class="sp-label">${esc(v.label)}</span>` : "";
    const frame = `<div class="sp-frame" style="aspect-ratio:${r.toFixed(4)}">
        <video controls muted loop playsinline preload="metadata" data-autoplay${v.poster ? ` poster="${esc(v.poster)}"` : ""} src="${esc(v.web || v.src)}"${v.web ? ` data-full="${esc(v.src)}"` : ""} aria-label="${esc(v.label || "Sample video")}"></video>
        ${kind === "alt" ? '<span class="sp-alt-tag" aria-hidden="true">Alternative look</span>' : ""}
        <p class="sp-missing" hidden>This video is on its way.</p>
      </div>`;
    const wrapped = kind === "phone" ? `<div class="sp-phone">${frame}<span class="sp-phone-bar" aria-hidden="true"></span></div>`
      : kind === "post" ? `<div class="sp-post"><div class="sp-post-head">${S.logo ? `<img src="${esc(S.logo)}" alt="">` : ""}<span><b>${esc(S.company)}</b><span>${esc(S.tour)}</span></span></div>${frame}</div>`
      : frame;
    const shapeName = kind === "phone" ? `<span class="sp-shape-name"><b>Vertical</b><span>${esc(v.use || "Instagram, Reels and Stories")}</span></span>`
      : kind === "post" ? `<span class="sp-shape-name"><b>Square</b><span>${esc(v.use || "Facebook and email newsletters")}</span></span>` : "";
    return `<figure class="sp-video sp-${kind}-vid${tall ? " tall" : ""}" style="--r:${r.toFixed(4)}">
      ${wrapped}
      <figcaption>${shapeName}${label}
        <span class="sp-actions">
          <button type="button" class="sp-fs" data-i="${i}">${FS}<span>Watch full screen</span></button>
          ${delivered && v.files ? v.files.map(f => `<a class="sp-dl" href="${esc(videoUrl(f.src))}" download="${esc(f.file)}" data-i="${i}" data-label="Download ${esc(f.label)}">${DL}<span>Download ${esc(f.label)}</span></a>`).join("") : review || showcase ? "" : `<a class="sp-dl" href="${esc(v.src)}" download="${esc(file)}" data-i="${i}">${DL}<span>Download HD file</span></a>`}
        </span>
        ${delivered ? `<span class="sp-quality">${esc(v.quality || "The downloads are the full-quality files.")}</span>` : showcase ? `<span class="sp-quality">Shown here at web quality. Clients get the full-quality files in HD and 4K.</span>` : review ? `<span class="sp-quality">Review copy, at web quality. The full-quality files come with the finished video.</span>` : `<span class="sp-quality">The download is the full-quality file: <b class="sp-res">the full-resolution video</b>.</span>`}</figcaption>
    </figure>`;
  };
  const vids = prep(S.videos);
  const mainV = vids.find(v => ratio(v.aspect) > 1.2) || vids[0];
  const others = vids.filter(v => v !== mainV);
  const altV = S.alt ? prep(S.alt.videos)[0] : null;
  const fixedNote = showcase ? `<aside class="sp-fixed">${PEN}<p><strong>Want one for your event?</strong> We’ll make a free sample of one day of your route, with no cost or obligation.</p></aside>` : delivered ? `<aside class="sp-fixed">${PEN}<p><strong>Paid in full. Thank you!</strong> The videos are yours to use on your website, YouTube, social media and emails.</p></aside>` : review ? `<aside class="sp-fixed">${PEN}<p>${S.version && S.version !== "First version" ? "<strong>Your changes are in.</strong> Have a look through, and tell us if anything isn’t right yet." : "<strong>One round of changes is included.</strong> Stops, wording, colors, timing: tell us anything you’d like different."}</p></aside>` : `<aside class="sp-fixed">${PEN}<p><strong>Nothing here is fixed.</strong> ${altV ? "These looks are just our suggestions" : "This look is just our suggestion"}. Colors, fonts, map style, icons and wording can all change.</p></aside>`;
  const mainBlock = mainV ? `
    <section class="sp-main" aria-label="${altV ? "Your look" : "Your sample"}">
      
      ${fig(mainV, "main")}
    </section>` : '<p class="small">Videos coming soon.</p>';
  const shapeVids = others.map(v => ratio(v.aspect) < 0.9 ? fig(v, "phone") : Math.abs(ratio(v.aspect) - 1) < 0.1 ? fig(v, "post") : fig(v, "plain")).join("");
  const shapeRows = others.map(v => { const r = ratio(v.aspect), n = r < 0.9 ? "Vertical" : Math.abs(r - 1) < 0.1 ? "Square" : "Widescreen"; return `<li><span>${n}</span><span>${esc(v.aspect || "")}</span></li>`; }).join("");
  const shapes = others.length ? `
    <section class="sp-shapes" aria-label="The same video in other shapes">
      <div class="sp-shapes-text">
        <p class="sp-shapes-eyebrow">Same video, every shape</p>
        <h2>Ready for Reels, Stories and the feed</h2>
        <p>Each shape is laid out again for its frame, not cropped, so the route, cards and logo always fit.</p>
        <ul><li><span>Widescreen</span><span>16:9 · above</span></li>${shapeRows}</ul>
      </div>
      ${shapeVids}
    </section>` : "";
  const altBlock = altV ? `
    <section class="sp-alt" aria-label="An alternative look, for comparison">
      <div class="sp-alt-banner">
        <div class="sp-alt-title"><span class="sp-alt-icon">${SWAP}</span><div>
          <p class="sp-alt-eyebrow">For comparison only</p>
          <h2>An alternative look${S.alt.name ? `: ${esc(S.alt.name)}` : ""}</h2>
          <p>The same route in a completely different style, and just one of many looks you can choose from.</p>
        </div></div>
        <a class="sp-alt-more" href="../../showcase/one-route-many-looks/">See other looks${ARROW}</a>
      </div>
      <div class="sp-alt-body">
        ${fig(altV, "alt")}
        <p class="sp-alt-note">Widescreen only. If you prefer this style, we can make all your videos in it.</p>
      </div>
    </section>` : "";
  // optional extra row, e.g. day clips: more: { title: "…", text: "…", videos: [ … ] }
  const moreVideos = S.more ? prep(S.more.videos).map(v => fig(v, "plain")).join("") : "";
  const more = moreVideos ? `
    <section class="sp-more-vids" aria-label="${esc(S.more.title || "More videos")}">
      ${S.more.title ? `<h2>${esc(S.more.title)}</h2>` : ""}${S.more.text ? `<p>${esc(S.more.text)}</p>` : ""}
      <div class="sp-videos">${moreVideos}</div>
    </section>` : "";

  document.getElementById("sample-page").innerHTML = `
  <div class="sp-stripe" aria-hidden="true"></div>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="../../" aria-label="Iterra Maps home">${LOGO}<span class="brand-name">Iterra <span>Maps</span></span></a>
      <p class="sp-for"><span>${review || showcase ? "Made for" : "Sample made for"}</span> ${client}</p>
    </div>
  </header>
  <main id="main" class="wrap sp">
    <section class="sp-hero">
      <div class="sp-hero-title"><p class="eyebrow">${showcase ? esc(S.eyebrow || `Made for ${S.company}`) : review ? esc(S.version || "First version") : "Free sample"}</p>
      <h1>${showcase ? `${esc(S.headline || S.tour)}` : delivered ? `${S.firstName ? `Hi ${esc(S.firstName)}, here’s ` : "Here’s "}your finished video: <em>${esc(S.tour)}</em>.` : review ? `${S.firstName ? `Hi ${esc(S.firstName)}, here’s ` : "Here’s "}the ${esc((S.version || "First version").toLowerCase())} of <em>${esc(S.tour)}</em>.` : `${greeting}<em>${esc(S.tour)}</em> in motion.`}</h1></div>
      ${altV ? `<div class="sp-look-head"><span class="sp-badge">${STAR}Your look</span>${S.look ? `<h2>${esc(S.look)}</h2>` : ""}</div>` : ""}
      <div class="sp-hero-side"><p class="lead">${intro}</p>${fixedNote}</div>
    </section>

    ${mainBlock}
    ${shapes}
    ${altBlock}
    ${more}

    <section class="sp-next">
      <div class="sp-includes">
        <h2>${showcase ? "What every video includes" : review ? "Your order" : feedback ? "What a finished version would include" : S.ask ? "What every video includes" : "What the full reel includes"}</h2>
        <ul>${S.includes.map(x => `<li>${esc(x)}</li>`).join("")}</ul>
      </div>
      <div class="sp-cta">${cta}
        <p class="sp-sign">— ${esc(S.from)} at Iterra Maps · <a href="mailto:${esc(S.email)}">${esc(S.email)}</a></p>
      </div>
    </section>

    <p class="small sp-private">${showcase ? `This page shows a video we made for ${esc(S.company)}, shared with people they introduced us to. It isn’t listed on the site or in search engines.` : `This page was made for ${esc(S.company)}. It isn’t listed on the site or in search engines, so only people you share the link with will find it. You’re welcome to share ${review ? "it" : "the sample"} with your team.`}</p>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="cols"><span class="brand-name">Iterra <span>Maps</span></span><span>Animated route maps</span><a href="mailto:${esc(S.email)}">${esc(S.email)}</a></div>
      <div class="cols"><a href="../../privacy.html">Privacy notice</a><a href="#" class="js-cookie-settings">Cookie settings</a><span>Map data in videos © OpenStreetMap contributors</span><span>© ${new Date().getFullYear()} Iterra Maps</span></div>
    </div>
  </footer>`;

  // uk: true in a page's settings switches the page's own wording to UK spelling (UK, Irish, NZ clients)
  if (S.uk) {
    document.documentElement.lang = "en-GB";
    const swap = t => t.replace(/\bcolors\b/g, "colours").replace(/\bcolor\b/g, "colour").replace(/\bColors\b/g, "Colours").replace(/business days/g, "working days");
    const tw = document.createTreeWalker(document.getElementById("sample-page"), NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) { const v = swap(n.nodeValue); if (v !== n.nodeValue) n.nodeValue = v; }
  }

  // logo that fails to load: show the name instead
  const logo = document.querySelector(".sp-logo");
  logo?.addEventListener("error", () => { logo.outerHTML = `<strong class="sp-client-name">${esc(S.company)}</strong>`; });

  // missing video: say so, and hide its download link
  document.querySelectorAll(".sp-video").forEach(fig => {
    const v = fig.querySelector("video");
    v.addEventListener("error", () => {
      if (v.dataset.full && v.getAttribute("src") !== v.dataset.full) { v.src = v.dataset.full; return; } // web copy not uploaded yet: play the full file
      v.hidden = true; fig.querySelector(".sp-missing").hidden = false; fig.querySelectorAll(".sp-dl").forEach(d => d.hidden = true); fig.querySelector(".sp-fs").hidden = true; fig.querySelector(".sp-quality").hidden = true;
      console.warn(`Sample page: couldn't load ${v.getAttribute("src")}`);
    });
    // only one video plays at a time
    v.addEventListener("play", () => document.querySelectorAll(".sp-video video").forEach(o => { if (o !== v && !o.paused) { o._ours = true; o.pause(); } }));
    // Google Analytics event (only sent if the visitor accepted analytics cookies): which prospect watched which video.
    // A video starting by itself doesn't count; the visitor pressing play, unmuting or going full screen does.
    let played = false;
    const watched = how => {
      if (played || typeof window.gtag !== "function") return; played = true;
      window.gtag("event", "sample_video_play", { company: S.company, tour: S.tour, video: v.getAttribute("src") || "", how });
    };
    v.addEventListener("play", () => { if (!v._ours) watched("play"); });
    v.addEventListener("volumechange", () => { if (!v.muted && v.volume > 0) watched("unmute"); });
    v.addEventListener("fullscreenchange", () => { if (document.fullscreenElement === v) watched("fullscreen"); });
    v.addEventListener("webkitbeginfullscreen", () => watched("fullscreen"));
  });

  // "Watch full screen": the same video, from the start, filling the screen, switched to the full-quality file.
  // iPhones only allow their own player full screen; anywhere without full screen, the file opens in a new tab.
  document.querySelectorAll(".sp-video").forEach(fig => {
    const v = fig.querySelector("video"), btn = fig.querySelector(".sp-fs"), dl = fig.querySelector(".sp-dl");
    const resLabel = () => {
      const w = v.videoWidth, h = v.videoHeight; if (!w || !h) return;
      const m = Math.min(w, h), name = m >= 2160 ? "4K" : m >= 1440 ? "Quad HD" : m >= 1080 ? "Full HD" : m >= 720 ? "HD" : "";
      const res = fig.querySelector(".sp-res"); if (res) res.textContent = `${name ? name + ", " : ""}${w} × ${h} pixels`;
    };
    v.addEventListener("loadedmetadata", resLabel); resLabel();
    const toFull = () => { // the full-quality file, from the start
      if (v.dataset.full && v.getAttribute("src") !== v.dataset.full) { v.src = v.dataset.full; }
      v.currentTime = 0; v._ours = true; v.play().catch(() => {});
    };
    btn.addEventListener("click", () => {
      const req = v.requestFullscreen || v.webkitRequestFullscreen;
      if (req) {
        Promise.resolve(req.call(v)).then(toFull).catch(() => window.open(dl ? dl.href : v.currentSrc, "_blank", "noopener"));
      } else if (v.webkitEnterFullscreen) { // iPhone: its own player, with the preview file (switching files would close it)
        try { v.currentTime = 0; v.play().catch(() => {}); v.webkitEnterFullscreen(); } catch { window.open(dl ? dl.href : v.currentSrc, "_blank", "noopener"); }
      } else window.open(dl ? dl.href : v.currentSrc, "_blank", "noopener");
      if (typeof window.gtag === "function") window.gtag("event", "sample_video_fullscreen_button", { company: S.company, tour: S.tour, video: dl.getAttribute("href") || "" });
    });
  });

  // The videos play by themselves, silently, while on screen (one at a time; not with reduced motion or data saver on).
  // A video the visitor pauses stays paused.
  (function autoplay() {
    const vids = [...document.querySelectorAll(".sp-video video[data-autoplay]")];
    if (!vids.length || !("IntersectionObserver" in window)) return;
    if (matchMedia("(prefers-reduced-motion: reduce)").matches || navigator.connection?.saveData) return;
    const io = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target;
      if (e.isIntersecting && e.intersectionRatio >= 0.25) { if (v.paused && !v._userPaused && !vids.some(o => o !== v && !o.paused)) start(v); } // never takes over from a video already playing
      else if (!e.isIntersecting && !v.paused) { v._ours = true; v.pause(); } // off screen: pause
    }), { threshold: [0, 0.25, 0.5] });
    const start = v => { v._ours = true; v.muted = true; v.play().catch(() => { v._ours = false; }); };
    vids.forEach(v => {
      v.addEventListener("pause", () => { if (v._ours) v._ours = false; else if (!v.ended) v._userPaused = true; });
      v.addEventListener("play", () => setTimeout(() => { v._ours = false; v._userPaused = false; }, 0)); // after the play listeners above have looked
      io.observe(v);
    });
  })();

  // Download buttons: browsers ignore "download" on links to another address (the videos are on media.iterramaps.com),
  // so fetch the file and save it from here instead. If that fails, open the video in a new tab.
  document.querySelectorAll(".sp-dl").forEach(a => a.addEventListener("click", () => {
    if (typeof window.gtag === "function") window.gtag("event", "sample_video_download", { company: S.company, tour: S.tour, video: a.getAttribute("href") || "" });
  }));
  document.querySelectorAll(".sp-dl").forEach(a => a.addEventListener("click", async e => {
    if (new URL(a.href, location.href).origin === location.origin) return;
    e.preventDefault();
    const label = a.querySelector("span"), was = label.textContent;
    label.textContent = "Downloading…";
    try {
      const r = await fetch(a.href, { mode: "cors" });
      if (!r.ok) throw new Error(r.status);
      const url = URL.createObjectURL(await r.blob());
      const tmp = Object.assign(document.createElement("a"), { href: url, download: a.getAttribute("download") });
      document.body.append(tmp); tmp.click(); tmp.remove();
      setTimeout(() => URL.revokeObjectURL(url), 60000);
    } catch { window.open(a.href, "_blank", "noopener"); }
    label.textContent = was;
  }));

  // file sizes on the download buttons
  document.querySelectorAll(".sp-dl").forEach(a => {
    fetch(a.href, { method: "HEAD" }).then(r => {
      const n = +r.headers.get("content-length");
      if (r.ok && n) a.querySelector("span").textContent = `${a.dataset.label || "Download HD file"} (${(n / 1048576).toFixed(0)} MB)`;
    }).catch(() => {});
  });

  document.title = document.title || `A sample for ${S.company} · Iterra Maps`;
})();
