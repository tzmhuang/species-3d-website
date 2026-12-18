"""Validate a survey collection and return its records keyed by filename."""

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

try:
    from jsonschema import Draft202012Validator
except ImportError:
    raise SystemExit("Install the validator with python3 -m pip install jsonschema==4.26.0")

ROOT = Path(__file__).resolve().parents[1]
CITATION = re.compile(r"\[([^\[\]\n]*)\]\[([^\[\]\n]*)\]")


def unique_keys(pairs):
    """Reject duplicate JSON keys before the parser can silently discard them."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def identities(paper):
    yield "title", " ".join(paper["title"].casefold().split())
    doi = paper["doi"].casefold()
    if doi:
        yield "doi", doi
    arxiv = paper["arxiv_id"].casefold()
    if doi.startswith("10.48550/arxiv."):
        doi_id = doi.removeprefix("10.48550/arxiv.")
        if arxiv and arxiv != doi_id:
            raise ValueError("arxiv_id and arXiv DOI disagree")
        arxiv = doi_id
    if arxiv:
        yield "arXiv", re.sub(r"v\d+$", "", arxiv)


def check_links(paper):
    for url in [*paper["links"].values(), *paper["references"].values()]:
        if url:
            parsed = urlsplit(url)
            if not parsed.hostname or parsed.username is not None or "\\" in url:
                raise ValueError(f"invalid URL {url!r}")
    for field, text in paper["summary"].items():
        for label, key in CITATION.findall(text):
            if not label.strip() or key not in paper["references"]:
                raise ValueError(f"summary.{field} has invalid reference [{label}][{key}]")


def load_keywords():
    try:
        groups = json.loads((ROOT / "keywords.json").read_text(encoding="utf-8"),
                            object_pairs_hook=unique_keys)
        if not isinstance(groups, dict) or not groups:
            raise ValueError("expected a mapping of categories to keyword lists")
        seen = set()
        for group, labels in groups.items():
            if not group.strip() or not isinstance(labels, list):
                raise ValueError(f"invalid category or keyword list {group!r}")
            for label in labels:
                if not isinstance(label, str) or not label or label != label.strip():
                    raise ValueError(f"invalid keyword {label!r} in {group}")
                if label.casefold() in seen:
                    raise ValueError(f"duplicate keyword {label!r} in {group}")
                seen.add(label.casefold())
        return groups
    except (OSError, ValueError) as exc:
        raise SystemExit(f"keywords.json — {exc}") from exc


def load_papers(directory=ROOT / "papers", *, groups=None):
    if groups is None:
        groups = load_keywords()
    vocabulary = {label for labels in groups.values() for label in labels}
    schema = json.loads((ROOT / "paper.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    records, seen = {}, {}
    for path in sorted(directory.glob("*.json")):
        try:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem):
                raise ValueError("use a lowercase, hyphen-separated filename")
            paper = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
            error = next(validator.iter_errors(paper), None)
            if error:
                raise ValueError(f"{error.json_path} {error.message}")
            unknown = set(paper["keywords"]) - vocabulary
            if unknown:
                raise ValueError(f"unknown keywords {sorted(unknown)} — check keywords.json")
            check_links(paper)
            for kind, value in identities(paper):
                if (kind, value) in seen:
                    raise ValueError(f"duplicate {kind} from {seen[kind, value]}")
                seen[kind, value] = path.name
            records[path.stem] = paper
        except (OSError, ValueError) as exc:
            raise SystemExit(f"{path.name} — {exc}") from exc
    if not records:
        raise SystemExit(f"No paper records in {directory}")
    return records


if __name__ == "__main__":
    print(f"Validated {len(load_papers())} papers.")
