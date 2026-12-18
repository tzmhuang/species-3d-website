const table = document.querySelector("table");
const search = document.querySelector("#search");
const years = document.querySelector("nav");
const expand = document.querySelector("#expand");
const clear = document.querySelector("#clear");
const tags = document.querySelector("#tags");
const selectedTags = new Set();
const sort = document.querySelector("#sort");
const sections = {
  problem_setting: "Problem setting",
  motivation: "Motivation",
  key_insight: "Key insight",
  method: "Method",
  results: "Results"
};

// Read author abstracts only on expansion. Prefer arXiv, then try the DOI.
async function getJSON(url) {
  const response = await fetch(url, { referrerPolicy: "no-referrer", signal: AbortSignal.timeout(12000) });
  if (!response.ok) throw Error("Request failed");
  return response.json();
}

async function abstractFor({ arxiv_id, doi }) {
  if (arxiv_id) {
    try {
      const id = arxiv_id.replace(/v\d+$/, "");
      const record = await getJSON("https://api.datacite.org/dois/10.48550/arXiv." + id);
      const entry = record.data.attributes.descriptions.find(d => d.descriptionType === "Abstract");
      if (entry?.description?.trim()) return entry.description;
    } catch {
      // Missing records and network failures both allow the DOI fallback.
    }
  }
  if (!doi) return "";
  const url = "https://api.openalex.org/works/https://doi.org/" + doi.split("/").map(encodeURIComponent).join("/");
  const record = await getJSON(url);
  // OpenAlex supplies word positions instead of a plain-text paragraph.
  const words = [];
  for (const [word, positions] of Object.entries(record.abstract_inverted_index || {})) {
    for (const position of positions) words[position] = word;
  }
  return words.join(" ");
}

async function showAbstract(element, paper) {
  if (element.dataset.state) return;
  element.dataset.state = "loading";
  element.textContent = "Loading abstract…";
  const text = await abstractFor(paper).catch(() => "");
  element.textContent = text || "Abstract unavailable. Use the paper link in this row.";
  if (text) element.dataset.state = "ready";
  else delete element.dataset.state;
}

function link(label, url) {
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.textContent = label;
  return anchor;
}

function addLinks(container, links, names) {
  for (const name of names) {
    if (links[name]) container.append(link(name === "pdf" ? "PDF" : name[0].toUpperCase() + name.slice(1), links[name]));
  }
  container.hidden = !container.childElementCount;
}

// Parse only [label][key]. Author-supplied HTML stays plain text.
function addCitations(container, text, references) {
  let start = 0;
  for (const match of text.matchAll(/\[([^\[\]\n]+)\]\[([^\[\]\n]+)\]/g)) {
    const [token, label, key] = match;
    container.append(text.slice(start, match.index), link(label, references[key]));
    start = match.index + token.length;
  }
  container.append(text.slice(start));
}

function renderPaper([id, paper]) {
  const row = document.querySelector("#paper").content.firstElementChild.cloneNode(true);
  const details = row.querySelector(".details");
  const button = row.querySelector(".toggle button");
  const author = paper.authors[0].trim().split(/\s+/).at(-1);
  row.id = id;
  row.dataset.year = paper.year;
  details.id = id + "-details";
  button.setAttribute("aria-controls", details.id);
  button.setAttribute("aria-label", "Details for " + paper.title);
  const title = row.querySelector(".title");
  const prefix = paper.title.match(/^\S+:\s/);
  if (prefix) {
    const name = document.createElement("span");
    name.textContent = prefix[0];
    title.append(name, paper.title.slice(prefix[0].length));
  } else {
    title.textContent = paper.title;
  }
  const keywords = row.querySelector(".keywords");
  for (const label of paper.keywords) keywords.append(tagButton(label), " ");
  row.querySelector(".authors").textContent = paper.authors.length > 1 ? author + " et al." : author;
  row.querySelector(".venue").textContent = paper.venue;
  row.querySelector(".year").textContent = paper.year;
  row.querySelector(".full").textContent = paper.authors.join(", ");
  addLinks(row.querySelector(".citation .links"), paper.links, ["paper", "pdf"]);
  addLinks(row.querySelector(".resources"), paper.links, ["project", "code", "dataset"]);
  const list = row.querySelector("dl");
  for (const [key, title] of Object.entries(sections)) {
    const term = document.createElement("dt");
    const description = document.createElement("dd");
    term.textContent = title;
    addCitations(description, paper.summary[key], paper.references);
    list.append(term, description);
  }
  table.append(row);

  function setOpen(open) {
    details.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
    button.textContent = open ? "Close" : "Details";
    if (open) showAbstract(row.querySelector(".abstract"), paper);
  }
  row.querySelector(".citation").addEventListener("click", event => {
    if (event.target.closest("a, [data-tag]")) return;
    if (!event.target.closest("button") && window.getSelection().toString()) return;
    setOpen(details.hidden);
    updateExpand();
  });
  const text = normalize([row.textContent, paper.arxiv_id, paper.doi].join(" "));
  // Keep year searches focused on publication year.
  row.querySelector(".date-added time").textContent = paper.date_added;
  const keys = {
    title: paper.title, authors: author, venue: paper.venue,
    year: paper.year, date_added: paper.date_added
  };
  return { row, details, setOpen, text, keys, keywords: paper.keywords, arxiv: paper.arxiv_id };
}

const normalize = text => text.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
let papers = [];
function updateExpand() {
  const closed = papers.some(p => !p.row.hidden && p.details.hidden);
  expand.textContent = closed ? "Expand all" : "Collapse all";
}
expand.addEventListener("click", () => {
  const visible = papers.filter(p => !p.row.hidden);
  const open = visible.some(p => p.details.hidden);
  visible.forEach(p => p.setOpen(open));
  updateExpand();
});

function tagButton(label) {
  const button = document.createElement("button");
  button.dataset.tag = label;
  button.textContent = label;
  button.addEventListener("click", () => {
    if (selectedTags.has(label)) selectedTags.delete(label);
    else selectedTags.add(label);
    filter();
  });
  return button;
}

function renderTags(groups) {
  const counts = new Map();
  for (const { keywords } of papers) {
    for (const tag of keywords) counts.set(tag, (counts.get(tag) || 0) + 1);
  }
  for (const [category, labels] of Object.entries(groups)) {
    if (!labels.length) continue;
    const group = document.createElement("div");
    group.className = "tag-group";
    const heading = document.createElement("h2");
    heading.textContent = category.replaceAll("_", " ").replace(/\b[a-z]/g, c => c.toUpperCase());
    const options = document.createElement("div");
    options.className = "tag-options";
    options.setAttribute("role", "group");
    options.setAttribute("aria-label", heading.textContent);
    for (const label of labels) {
      const count = counts.get(label) || 0;
      const button = tagButton(label);
      button.setAttribute("aria-label", label + ", " + count + (count === 1 ? " paper" : " papers"));
      const total = document.createElement("span");
      total.textContent = count;
      button.append(total);
      options.append(button);
    }
    group.append(heading, options);
    tags.append(group);
  }
  tags.hidden = !tags.childElementCount;
}

// Moving each tbody keeps the citation and its expanded details together.
const collator = new Intl.Collator("en", { sensitivity: "base", numeric: true });
const isDateColumn = column => column === "year" || column === "date_added";
function sortPapers() {
  const [column, direction] = sort.value.split("-");
  const ascending = direction === "ascending";
  const label = isDateColumn(column) ? (ascending ? "oldest" : "newest") : (ascending ? "A–Z" : "Z–A");
  for (const button of table.tHead.querySelectorAll("button")) {
    const active = button.dataset.sort === column;
    if (active) button.parentElement.setAttribute("aria-sort", direction);
    else button.parentElement.removeAttribute("aria-sort");
    button.querySelector("span").textContent = active ? " · " + label : "";
  }
  papers.sort((a, b) => {
    const order = column === "year"
      ? a.keys.year - b.keys.year || collator.compare(a.arxiv, b.arxiv)
      : collator.compare(a.keys[column], b.keys[column]);
    return (ascending ? order : -order) || collator.compare(a.keys.title, b.keys.title);
  });
  for (const { row } of papers) table.append(row);
}

table.tHead.addEventListener("click", event => {
  const column = event.target.closest("[data-sort]")?.dataset.sort;
  if (!column) return;
  const [current, direction] = sort.value.split("-");
  const descending = column === current ? direction === "ascending" : isDateColumn(column);
  sort.value = column + (descending ? "-descending" : "-ascending");
  sortPapers();
});
sort.addEventListener("change", sortPapers);

function filter() {
  const year = years.querySelector('[aria-pressed="true"]').dataset.year;
  const terms = normalize(search.value).split(" ");
  const selected = [...selectedTags];
  for (const button of document.querySelectorAll("[data-tag]")) {
    button.setAttribute("aria-pressed", String(selectedTags.has(button.dataset.tag)));
  }
  let count = 0;
  for (const { row, text, keywords } of papers) {
    row.hidden = Boolean(year && row.dataset.year !== year)
      || !terms.every(term => text.includes(term))
      || !selected.every(tag => keywords.includes(tag));
    if (!row.hidden) count++;
  }
  const status = (count === papers.length ? "" : count + " of ") +
    papers.length + (papers.length === 1 ? " paper" : " papers");
  document.querySelector('[role="status"]').textContent = status;
  document.querySelector(".mobile-sort span").textContent = status;
  clear.hidden = !year && !search.value && !selected.length;
  document.querySelector("#empty").hidden = count > 0;
  expand.hidden = !count;
  updateExpand();
}

years.addEventListener("click", event => {
  if (!event.target.matches("button")) return;
  for (const button of years.children) {
    button.setAttribute("aria-pressed", String(button === event.target));
  }
  filter();
});
search.addEventListener("input", filter);
clear.addEventListener("click", () => {
  search.value = "";
  selectedTags.clear();
  years.firstElementChild.click();
  search.focus();
});

async function loadSurvey() {
  const [records, groups] = await Promise.all([
    window.surveyPapers ?? getJSON("papers.json"),
    window.surveyKeywords ?? getJSON("keywords.json")
  ]);
  papers = Object.entries(records).map(renderPaper);
  renderTags(groups);
  sortPapers();
  document.querySelector(".mobile-sort").hidden = false;
  for (const year of new Set(papers.map(p => p.row.dataset.year))) {
    const button = document.createElement("button");
    button.dataset.year = year;
    button.textContent = year;
    button.setAttribute("aria-pressed", "false");
    years.append(button);
  }
  document.querySelector(".tools").hidden = false;
  filter();
}

loadSurvey().catch(() => {
  const message = document.querySelector("#message");
  message.hidden = false;
  message.textContent = "Could not load the survey. Reload the page or rebuild the local paper index.";
});
