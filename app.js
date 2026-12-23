const PILLARS = [
  { id: "positivity", name: "Positivity",
    about: "Good news, kind acts and the little things that keep you going.",
    ideas: ["A kind thing a stranger did for you", "How you got through a hard week", "Something you are thankful for today", "A good deed you saw in your barangay or neighbourhood"] },
  { id: "fitness", name: "Fitness",
    about: "Any movement counts, from a walk to the market to a big race.",
    ideas: ["Your favourite way to move", "How you started, even if it was slow", "An exercise you can do at home with no equipment", "How you fit it into a busy day"] },
  { id: "healthy-eating", name: "Healthy Eating",
    about: "Real food from real kitchens, on a real budget.",
    ideas: ["A healthy home recipe your family loves", "How you eat well without spending a lot", "A vegetable dish that wins over picky eaters", "One food habit you changed"] },
  { id: "relationships", name: "Relationships",
    about: "Family, friends and the people who make a long life worth living.",
    ideas: ["A family tradition you want to keep alive", "Advice from a lolo, a lola or an older friend", "How you stay close with someone far away", "A friendship that changed you"] }
];
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
const icon = id => `<svg class="ic" aria-hidden="true"><use href="#i-${id}"/></svg>`;
const form = $("form");
// ---------- pages ----------
$("tiles").innerHTML = PILLARS.map(p =>
  `<a class="tile t-${p.id}" href="#${p.id}">${icon(p.id)}<h3>${p.name}</h3><span>${p.about}</span><u>Open ${p.name}</u></a>`).join("");

function entryCard(e) {
  const link = /^https?:\/\//i.test(e.link || "") ? `<p><a href="${esc(e.link)}" target="_blank" rel="noopener">Watch the video</a></p>` : "";
  return `<article class="entry"><h3>${esc(e.title)}</h3><p>${esc(e.story)}</p>${link}<p class="by">${esc([e.name, e.place].filter(Boolean).join(", "))}</p></article>`;
}

function drawRoom(p) {
  const list = ENTRIES.filter(e => e.pillar === p.id);
  $("room").innerHTML = `
  <section class="band room-top t-${p.id}">
    <a class="back" href="#pillars">Back to all pillars</a>
    <div class="room-head">${icon(p.id)}<div><h1>${p.name}</h1><p>${p.about}</p></div></div>
  </section>
  <section class="band cream ideas">
    <h2>Not sure what to share?</h2>
    <ul>${p.ideas.map(i => `<li>${i}</li>`).join("")}</ul>
  </section>
  <section class="band sun">
    <h2>${list.length ? "From the community" : "Yours could be the first"}</h2>
    ${list.length ? `<div class="wall">${list.map(entryCard).join("")}</div>`
      : `<div class="empty"><p class="lead">No ${p.name} entries yet. Approved ones will appear here.</p><a class="btn" href="#share">Share a ${p.name} entry</a></div>`}
  </section>`;
}

function route() {
  const id = location.hash.slice(1);
  const p = PILLARS.find(x => x.id === id);
  if (p) {
    drawRoom(p);
    $("p-" + p.id).checked = true;
    links();
  }
  if (p || id !== "share") {
    $("room").hidden = !p;
    $("home").hidden = Boolean(p);
  }
  if (p || !id || id === "home") window.scrollTo({ top: 0, behavior: "instant" });
  else $(id)?.scrollIntoView();
}

// ---------- sending ----------
const chosen = () => PILLARS.find(p => p.id === form.pillar.value);

// The Gmail button starts an email that already has the pillar in its subject.
function links() {
  const p = chosen();
  const q = encodeURIComponent;
  const body = "My name:\nTown or city:\nMy story:\n\nVideo link (or attach your photo or video):\n";
  $("gmail").href = `https://mail.google.com/mail/?view=cm&fs=1&to=${q(CONFIG.email)}&su=${q((p ? p.name : "My pillar") + ": ")}&body=${q(body)}`;
}

function formLink() {
  const u = new URL(CONFIG.formUrl);
  const p = chosen();
  if (p && CONFIG.formPillarField) u.searchParams.set(CONFIG.formPillarField, p.name);
  return u.href;
}

form.addEventListener("change", links);
form.addEventListener("submit", e => {
  e.preventDefault();
  const a = Object.assign(document.createElement("a"), { href: formLink(), target: "_blank", rel: "noopener" });
  document.body.append(a);
  a.click();
  a.remove();
});
$("copyAddr").onclick = async e => {
  const b = e.currentTarget;
  try { await navigator.clipboard.writeText(CONFIG.email); b.textContent = "Copied"; }
  catch { b.textContent = "Please select and copy it"; }
  setTimeout(() => b.textContent = "Copy address", 2200);
};

// ---------- start ----------
$("mailLink").textContent = CONFIG.email;
$("mailLink").href = "mailto:" + CONFIG.email;
$("yt").href = CONFIG.youtube;
$("viaForm").hidden = !CONFIG.formUrl;
$("soon").hidden = Boolean(CONFIG.formUrl);
links();
addEventListener("hashchange", route);
route();
