import Fuse from "./vendor/fuse.min.js";

const SITE_NAME = "Technology and Finance Glossary";
const RECENT_KEY = "glossary-recent";
const RECENT_MAX = 12;
const RESULTS_MAX = 40;

const $ = (id) => document.getElementById(id);
const view = $("view");
const status = $("status");
const box = $("search");

let entries = [];
let letters = [];
let byId = new Map();
let findTerm;
let findText;

/* ---------- small helpers ---------- */

// Makes an element. Text is always added as text, never as HTML.
function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(props)) node.setAttribute(name, value);
  node.append(...children);
  return node;
}

const link = (entry, text = entry.term) => el("a", { href: "#" + entry.id }, text);

function pieces(list, withLinks = true) {
  return list.map((piece) => {
    if (typeof piece === "string") return piece;
    if (piece.code) return el("code", {}, piece.code);
    if (piece.em) return el("em", {}, piece.em);
    return withLinks ? link(byId.get(piece.to), piece.text) : piece.text;
  });
}

/* ---------- one entry ---------- */

function content(entry, withLinks = true) {
  const parts = [];
  if (entry.example) {
    parts.push(el("p", { class: "example" },
      el("span", { class: "label" }, "Example: "), ...pieces(entry.example, withLinks)));
  }
  if (entry.note) {
    parts.push(el("p", { class: "note" },
      el("span", { class: "label" }, "Other meaning: "), ...pieces(entry.note, withLinks)));
  }
  return parts;
}

function card(entry) {
  const node = el("article", { class: "entry" },
    el("h2", { tabindex: "-1" }, link(entry)),
    el("p", {}, ...pieces(entry.definition)),
    ...content(entry));
  if (entry.sameWord) {
    const others = entry.sameWord.flatMap((id, i) => [i ? ", " : "", link(byId.get(id))]);
    node.append(el("p", { class: "note" }, el("span", { class: "label" }, "See also: "), ...others));
  }
  const copy = el("button", { type: "button", "aria-label": `Copy the link to ${entry.term}` }, "Copy link");
  copy.addEventListener("click", () => copyLink(entry, copy));
  node.append(copy);
  return node;
}

async function copyLink(entry, button) {
  const address = location.href.split("#")[0] + "#" + entry.id;
  try {
    await navigator.clipboard.writeText(address);
    button.textContent = "Link copied";
    setTimeout(() => { button.textContent = "Copy link"; }, 2000);
  } catch {
    prompt("Copy this link:", address);
  }
}

/* ---------- recently viewed, kept in this browser only ---------- */

function recent() {
  try {
    const ids = JSON.parse(localStorage.getItem(RECENT_KEY));
    return Array.isArray(ids) ? ids.filter((id) => byId.has(id)) : [];
  } catch { return []; }
}

function saveRecent(ids) {
  try { localStorage.setItem(RECENT_KEY, JSON.stringify(ids)); } catch { /* storage is off */ }
}

const remember = (id) =>
  saveRecent([id, ...recent().filter((other) => other !== id)].slice(0, RECENT_MAX));

/* ---------- search ---------- */

const escapeRegExp = (text) => text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const startsWord = (text) => new RegExp("(^|[^\\p{L}\\p{N}])" + escapeRegExp(text), "iu");

// Best matches first: the term itself, then the start of a term, then a term
// spelled a little differently, and only then words inside definitions.
function search(query) {
  const wanted = query.toLowerCase();
  const found = new Map();
  if (!/[\p{L}\p{N}]/u.test(wanted)) return [];
  const add = (entry, rank) => {
    if (!found.has(entry) || found.get(entry) > rank) found.set(entry, rank);
  };
  const phrase = startsWord(wanted);
  const words = wanted.split(/\s+/).map(startsWord);

  for (const entry of entries) {
    for (const name of [entry.term, ...entry.names]) {
      const text = name.toLowerCase();
      if (text === wanted) add(entry, 0);
      else if (text.startsWith(wanted)) add(entry, 1);
      else if (phrase.test(text)) add(entry, 2);
      else if (wanted.length > 2 && text.includes(wanted)) add(entry, 3);
    }
    if (phrase.test(entry.search)) add(entry, 5);
    else if (words.every((word) => word.test(entry.search) || word.test(entry.term))) add(entry, 6);
  }
  if (wanted.length > 2) {
    for (const hit of findTerm.search(wanted)) add(hit.item, 4 + hit.score);
  }
  // Only look for misspelled words inside definitions if nothing else was found.
  if (wanted.length > 3 && !found.size) {
    for (const hit of findText.search(wanted)) add(hit.item, 7 + hit.score);
  }
  return [...found].sort((a, b) => a[1] - b[1]).map(([entry]) => entry);
}

/* ---------- views ---------- */

function show(title, message, ...nodes) {
  document.title = title ? `${title} - ${SITE_NAME}` : SITE_NAME;
  status.textContent = message;
  view.className = "";
  view.replaceChildren(...nodes);
}

function markLetter(letter) {
  for (const a of $("letters").children) {
    if (a.textContent === letter) a.setAttribute("aria-current", "true");
    else a.removeAttribute("aria-current");
  }
}

const wordList = (list) => el("ul", { class: "words" }, ...list.map((e) => el("li", {}, link(e))));

function showHome() {
  const nodes = [];
  const seen = recent();
  if (seen.length) {
    const clear = el("button", { type: "button" }, "Clear this list");
    clear.addEventListener("click", () => { saveRecent([]); showHome(); box.focus(); });
    nodes.push(el("section", { class: "recently" }, el("h1", {}, "Recently viewed"),
      el("ul", { class: "recent" }, ...seen.map((id) => el("li", {}, link(byId.get(id))))), clear));
  }
  for (const letter of letters) {
    nodes.push(el("h2", {}, letter), wordList(entries.filter((e) => e.letter === letter)));
  }
  show("", "", ...nodes);
  view.className = "home";
  markLetter(null);
}

function showLetter(letter) {
  show(letter, "", el("h1", {}, letter),
    ...entries.filter((e) => e.letter === letter).map(card));
  markLetter(letter);
}

function showEntry(entry) {
  show(entry.term, "", card(entry));
  view.className = "single";
  markLetter(entry.letter);
  remember(entry.id);
  view.querySelector("h2").focus({ preventScroll: true });
}

function showResults(query) {
  const found = search(query);
  const shown = found.slice(0, RESULTS_MAX);
  let message = `${found.length} ${found.length === 1 ? "entry" : "entries"} for "${query}"`;
  if (!found.length) message = `Nothing found for "${query}". Try a shorter word, or browse by letter.`;
  else if (found.length > shown.length) message += `. Showing the first ${shown.length}`;
  show(query, message, ...shown.map(card));
  view.className = "results";
  markLetter(null);
}

/* ---------- addresses: #settlement, #letter/S, #search/comit ---------- */

function route() {
  let hash = location.hash.slice(1);
  try { hash = decodeURIComponent(hash); } catch { /* keep it as typed */ }

  const query = hash.startsWith("search/") ? hash.slice(7).trim() : "";
  if (box.value.trim() !== query) box.value = query;

  if (query) showResults(query);
  else if (hash.startsWith("letter/") && letters.includes(hash.slice(7))) showLetter(hash.slice(7));
  else if (byId.has(hash)) showEntry(byId.get(hash));
  else if (hash) {
    const matches = entries.filter((e) => e.aliases.includes(hash));
    if (matches.length === 1) showEntry(matches[0]);
    else if (matches.length) show(hash, `"${hash}" has ${matches.length} entries`, ...matches.map(card));
    else {
      showHome();
      status.textContent = `There is no entry at the address "${hash}". Search for the word, or choose it below.`;
    }
  } else showHome();
  scrollTo(0, history.state?.y ?? 0);
}

function typed() {
  const query = box.value.trim();
  const address = query ? "#search/" + encodeURIComponent(query) : "#";
  // One step in the browser's history for a whole search, not one per key.
  if (location.hash.startsWith("#search/")) history.replaceState(null, "", address);
  else history.pushState(null, "", address);
  if (query) showResults(query);
  else showHome();
  scrollTo(0, 0);
}

/* ---------- print ---------- */

function fillPaper() {
  if ($("paper").childElementCount) return;
  $("paper").append(el("h1", {}, SITE_NAME), ...letters.map((letter) =>
    el("section", { class: "letter" }, el("h2", {}, letter),
      ...entries.filter((e) => e.letter === letter).map((entry) =>
        el("div", { class: "entry" },
          el("p", {}, el("strong", {}, entry.term + ": "), ...pieces(entry.definition, false)),
          ...content(entry, false))))));
}

/* ---------- start ---------- */

async function start() {
  const answer = await fetch("glossary.json");
  if (!answer.ok) throw new Error(`glossary.json: ${answer.status}`);
  entries = await answer.json();
  byId = new Map(entries.map((e) => [e.id, e]));
  letters = [...new Set(entries.map((e) => e.letter))];
  findTerm = new Fuse(entries, { keys: ["names"], includeScore: true, threshold: 0.3 });
  findText = new Fuse(entries, {
    keys: ["search"], includeScore: true, threshold: 0.2, ignoreLocation: true, minMatchCharLength: 3,
  });

  $("letters").append(...letters.map((l) => el("a", { href: "#letter/" + l }, l)));
  box.addEventListener("input", typed);
  $("search-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const first = box.value.trim() && search(box.value.trim())[0];
    if (first) location.hash = first.id;
  });
  addEventListener("hashchange", route);
  // Note how far down the page we were, so that Back returns to the same place.
  addEventListener("click", (event) => {
    if (event.target.closest?.("a")) history.replaceState({ y: scrollY }, "");
  }, true);
  addEventListener("beforeprint", fillPaper);
  $("print").addEventListener("click", () => print());
  addEventListener("keydown", (event) => {
    const typing = event.target.closest?.("input, textarea");
    if (event.key === "/" && !typing && !event.ctrlKey && !event.metaKey && !event.altKey) {
      event.preventDefault();
      box.focus();
      box.select();
    }
  });
  route();
}

start().catch((problem) => {
  console.error(problem);
  show("", "The glossary could not be loaded. Check your connection and reload the page.");
});
