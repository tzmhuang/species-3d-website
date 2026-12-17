"""Find papers locally and append only screened selections to daily review tables."""

import argparse
import html
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote, unquote
from xml.etree.ElementTree import ParseError

import sources
from validate import ROOT, identities, load_keywords, load_papers, unique_keys

REPORTS = ROOT / "candidates"
HEADER = "| # | Paper | Venue | Year | Keywords | Relevance | Decision |"
DIVIDER = "|---|---|---|---|---|---|---|"
DECISIONS = {"Pending", "Accepted", "Rejected", "Added"}
LINKS = {
    "arxiv_id": "https://arxiv.org/abs/",
    "doi": "https://doi.org/",
    "s2_id": "https://www.semanticscholar.org/paper/",
}


def clean(text):
    return " ".join(str(text or "").split())


def normalize(paper):
    row = {key: clean(paper.get(key)) for key in (*LINKS, "title", "year", "venue", "abstract")}
    row["arxiv_id"] = re.sub(r"v\d+$", "", row["arxiv_id"], flags=re.I)
    if row["arxiv_id"] and not re.fullmatch(r"(?:\d{4}\.\d{4,5}|[a-zA-Z.-]+/\d{7})", row["arxiv_id"]):
        raise ValueError(f"invalid arXiv ID {row['arxiv_id']!r}")
    if row["doi"] and not re.fullmatch(r"10\.\d{4,9}/\S+", row["doi"]):
        raise ValueError(f"invalid DOI {row['doi']!r}")
    row["authors"] = paper.get("authors") or []
    row["id"] = row["arxiv_id"] or row["doi"] or row["s2_id"]
    if not row["title"] or not row["id"]:
        raise ValueError("paper needs a title and an arXiv, DOI or Semantic Scholar identifier")
    return row


def keys(paper):
    # Reuse the survey's DOI and version-free arXiv matching, including arXiv DOIs.
    result = set(identities(paper))
    title = unicodedata.normalize("NFKC", paper["title"]).casefold()
    title = re.sub(r"[\W_]+", "", title)
    if title:
        result.add(("normalized", title))
    if paper.get("s2_id"):
        result.add(("s2", paper["s2_id"]))
    return result


def cell(text):
    # Keep external titles and notes as text, including pipes and link syntax.
    escaped = html.escape(clean(text), quote=False)
    return re.sub(r"[|\\\[\]*_\x60~]", lambda m: f"&#{ord(m[0])};", escaped)


def links(paper):
    parts = []
    for key, prefix in LINKS.items():
        if paper[key]:
            label = cell(paper["title"]) if not parts else key.upper().removesuffix("_ID")
            parts.append(f"[{label}]({prefix}{quote(paper[key], safe='/:')})")
    return " · ".join(parts)


def rows(path):
    """Read the human-editable table. Stop on broken history rather than resurface papers."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if HEADER not in lines:
        raise ValueError(f"{path}: missing review table header")
    first = lines.index(HEADER) + 2
    if len(lines) <= first or lines[first - 1] != DIVIDER:
        raise ValueError(f"{path}: malformed review table")
    for number, line in enumerate(lines[first:], 1):
        line_no = first + number
        if not line.strip():
            if number == 1 or any(re.match(r"\s*\|\s*\d+\s*\|", s) for s in lines[line_no:]):
                raise ValueError(f"{path}:{line_no}: unexpected gap in the review table")
            break
        fields = [part.strip() for part in line.strip().strip("|").split("|")]
        if (not line.strip().startswith("|") or len(fields) != 7
                or fields[0] != str(number) or fields[-1] not in DECISIONS):
            raise ValueError(f"{path}:{line_no}: invalid review row or decision")
        paper = {}
        for label, url in re.findall(r"\[(.*?)\]\(([^)]*)\)", fields[1]):
            paper.setdefault("title", html.unescape(label))
            for key, prefix in LINKS.items():
                if url.startswith(prefix) and url != prefix:
                    paper[key] = unquote(url[len(prefix):])
                    break
            else:
                raise ValueError(f"{path}:{line_no}: invalid paper link")
        yield normalize(paper), fields[-1]


def history(papers):
    published = {key for p in papers.values() for key in keys(p)}
    reviewed = set()
    for path in sorted(REPORTS.glob("????-??-??/README.md")):
        for paper, decision in rows(path):
            identity = keys(paper)
            if reviewed & identity:
                raise ValueError(f"{path}: duplicate candidate {paper['title']}")
            if decision == "Added" and not published & identity:
                raise ValueError(f"{path}: missing paper marked Added: {paper['title']}")
            reviewed.update(identity)
    return published | reviewed


def review_text(index, paper, review, vocabulary):
    keywords = review["keywords"]
    if not isinstance(keywords, list) or len(set(keywords)) != len(keywords) or set(keywords) - vocabulary:
        raise ValueError(f"invalid keywords for {paper['id']}, check keywords.json")
    relevance = review["relevance"]
    if relevance not in ("Relevant", "Potentially relevant"):
        raise ValueError("shortlist only Relevant or Potentially relevant papers")
    for field in ("summary", "why"):
        if not isinstance(review[field], str) or not clean(review[field]):
            raise ValueError(f"missing {field} for {paper['id']}")
    values = [cell(paper["venue"]), cell(paper["year"]), cell(", ".join(keywords))]
    row = [str(index), links(paper), *(value or "—" for value in values), relevance, "Pending"]
    note = (f"### {index}. {cell(paper['title'])}\n\n"
            f"**Summary** {cell(review['summary'])}\n\n"
            f"**Why relevant** {cell(review['why'])}")
    return "| " + " | ".join(row) + " |", note


def shortlist(args, known, vocabulary):
    results = {}
    for line in args.results.read_text(encoding="utf-8").splitlines():
        record = json.loads(line, object_pairs_hook=unique_keys)
        if record["id"] in results:
            raise ValueError("duplicate result ID")
        results[record["id"]] = normalize(record)
    selected = json.load(sys.stdin, object_pairs_hook=unique_keys)
    if not isinstance(selected, list):
        raise ValueError("expected a list of reviewed selections on stdin")

    path = REPORTS / args.date.isoformat() / "README.md"
    if path.exists():
        original = path.read_text(encoding="utf-8")
        count = sum(1 for _ in rows(path))
    else:
        original = f"# Paper discovery — {args.date}\n\n{HEADER}\n{DIVIDER}\n"
        count = 0
    table, notes = [], []
    for item in selected:
        paper = results[item["id"]]
        identity = keys(paper)
        if known & identity:
            continue
        row, note = review_text(count + len(table) + 1, paper, item, vocabulary)
        table.append(row)
        notes.append(note)
        known.update(identity)
    if table:
        lines = original.splitlines()
        first = lines.index(HEADER) + 2
        lines[first + count:first + count] = table
        total = count + len(table)
        potential = sum(" | Potentially relevant | " in line for line in lines[first:first + total])
        stats = f"**{total} for review** · {total - potential} relevant · {potential} potentially relevant"
        if re.match(r"^\*\*\d+ for review\*\*", lines[2]):
            lines[2] = stats
        else:
            lines[2:2] = [stats, ""]
        content = "\n".join(lines).rstrip("\n") + "\n\n" + "\n\n".join(notes) + "\n"
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_text(encoding="utf-8") != original:
            raise ValueError(f"{path} changed during screening, retry the shortlist")
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as tmp:
            tmp.write(content)
        Path(tmp.name).replace(path)
    print(f"{path.relative_to(ROOT)} — appended {len(table)}, skipped {len(selected) - len(table)}")


def unseen(records, known):
    """Join aliases transitively, even if an arXiv-to-DOI link arrives last."""
    aliases, groups = {}, {}
    for index, paper in enumerate(records):
        identity = keys(paper)
        matches = {aliases[k] for k in identity if k in aliases}
        batch = []
        for old in sorted(matches):
            other_keys, other_records = groups.pop(old)
            identity.update(other_keys)
            batch.extend(other_records)
        batch.append(paper)
        first = min(matches, default=index)
        groups[first] = identity, batch
        for key in identity:
            aliases[key] = first

    for identity, batch in groups.values():
        if known & identity:
            continue
        result = batch[0].copy()
        for paper in batch[1:]:
            for field in (*LINKS, "abstract", "authors", "year", "venue"):
                if not result[field]:
                    result[field] = paper[field]
            if paper["doi"] and result["doi"].lower().startswith("10.48550/arxiv."):
                result["doi"] = paper["doi"]
            if paper["venue"] and result["venue"] == "arXiv":
                result["venue"] = paper["venue"]
                result["year"] = paper["year"] or result["year"]
        yield {**normalize(result), "sources": list(dict.fromkeys(p["source"] for p in batch))}


def search(args, papers, known):
    seeds = list(papers) if "all" in args.seed else list(dict.fromkeys(args.seed))
    if (not args.queries and not seeds) or any(not re.search(r"\w", q) for q in args.queries):
        raise ValueError("supply a search query or --seed PAPER")
    if set(seeds) - papers.keys():
        raise ValueError("use paper filenames without .json for --seed")
    if not 1 <= args.limit <= 100:
        raise ValueError("--limit must be between 1 and 100")
    jobs = []
    for query in dict.fromkeys(args.queries):
        if args.source != "s2":
            jobs.append((f"arXiv {query}", sources.arxiv, {"query": query, "since": args.since}))
        if args.source != "arxiv":
            jobs.append((f"S2 {query}", sources.scholar, {"query": query, "since": args.since}))
    for seed in seeds:
        jobs.append((f"Related to {seed}", sources.scholar, {"seed": papers[seed]}))

    records = []
    failed = skipped = 0
    for label, fetch, params in jobs:
        try:
            batch = fetch(limit=args.limit, **params)
            print(f"{label}: {len(batch)} results", file=sys.stderr)
        except (OSError, ValueError, ParseError, KeyError, TypeError) as exc:
            print(f"Failed {label}: {exc}", file=sys.stderr)
            failed += 1
            continue
        for record in batch:
            try:
                records.append({**normalize(record), "source": label})
            except ValueError as exc:
                print(f"Skipped result from {label}: {exc}", file=sys.stderr)
                skipped += 1
    results = list(unseen(records, known))
    for paper in results:
        print(json.dumps(paper, ensure_ascii=False))
    print(f"Retrieved {len(records)}, unseen after deduplication {len(results)}.", file=sys.stderr)
    if failed or skipped:
        raise SystemExit(f"Incomplete scan: {failed} of {len(jobs)} requests failed, {skipped} invalid hits.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("search", help="print unseen results as JSON Lines")
    scan.add_argument("queries", nargs="*", help="plain-language search phrases")
    scan.add_argument("--source", choices=["arxiv", "s2", "both"], default="both")
    scan.add_argument("--seed", action="append", default=[], help="S2 recommendations for a paper key or all")
    scan.add_argument("--limit", type=int, default=15, help="results per query and seed, 1–100")
    scan.add_argument("--since", type=date.fromisoformat, help="query date floor YYYY-MM-DD, excludes seeds")
    save = commands.add_parser("shortlist", help="append selections from stdin to the review table")
    save.add_argument("results", type=Path, help="temporary output of search")
    save.add_argument("--date", type=date.fromisoformat, default=date.today())
    commands.add_parser("check", help="check all paper and review records")
    args = parser.parse_args()
    groups = load_keywords()
    papers = load_papers(groups=groups)
    known = history(papers)
    if args.command == "search":
        search(args, papers, known)
    elif args.command == "shortlist":
        shortlist(args, known, {label for labels in groups.values() for label in labels})
    else:
        reports = list(REPORTS.glob("????-??-??/README.md"))
        print(f"Checks passed. Papers {len(papers)} · daily reports {len(reports)}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"Discovery error: {error}")
