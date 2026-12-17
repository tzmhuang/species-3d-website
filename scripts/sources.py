"""Small, sequential clients for arXiv and Semantic Scholar."""

import json
import os
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, urlopen

ARXIV = "https://export.arxiv.org/api/query"
S2 = "https://api.semanticscholar.org"
FIELDS = "title,year,venue,abstract,externalIds,authors"
_next_request = {}


def fetch(url, **params):
    host = urlsplit(url).hostname
    key = os.getenv("S2_API_KEY") if url.startswith(S2 + "/") else None
    headers = {"User-Agent": "Species3D-Survey/1.0"}
    request = Request(url + "?" + urlencode(params), headers=headers)
    if key:
        request.add_unredirected_header("x-api-key", key)
    for attempt in range(3):
        time.sleep(max(0, _next_request.get(host, 0) - time.monotonic()))
        _next_request[host] = time.monotonic() + (1.1 if key else 3.1)
        try:
            with urlopen(request, timeout=25) as response:
                return response.read()
        except OSError as exc:
            wait = 4 * 2**attempt
            if isinstance(exc, HTTPError):
                if exc.code not in (429, 500, 502, 503, 504):
                    raise
                retry = (exc.headers or {}).get("Retry-After", "")
                if retry.isdigit():
                    wait = max(wait, int(retry))
            if attempt == 2 or wait > 60:
                raise
            time.sleep(wait)


def arxiv(query, limit, since):
    terms = " AND ".join(f'all:"{word}"' for word in query.replace('"', "").split())
    if since:
        now = datetime.now(timezone.utc)
        terms += f" AND submittedDate:[{since:%Y%m%d}0000 TO {now:%Y%m%d%H%M}]"
    response = fetch(ARXIV, search_query=terms, max_results=limit,
                     sortBy="submittedDate", sortOrder="descending")
    feed = ET.fromstring(response)
    if not feed.tag.endswith("}feed"):
        raise ValueError("invalid arXiv feed")
    results = []
    for entry in feed.findall("{*}entry"):
        url = entry.findtext("{*}id", "")
        if "/abs/" not in url:
            raise ValueError(entry.findtext("{*}summary", "invalid arXiv entry"))
        results.append({
            "arxiv_id": url.split("/abs/")[1],
            "doi": entry.findtext("{*}doi", ""),
            "title": entry.findtext("{*}title"),
            "abstract": entry.findtext("{*}summary", ""),
            "authors": [a.text for a in entry.findall("{*}author/{*}name")],
            "year": entry.findtext("{*}published", "")[:4],
            "venue": "arXiv",
        })
    return results


def scholar(limit, *, query=None, seed=None, since=None):
    params = {"fields": FIELDS}
    if seed:
        if seed["arxiv_id"]:
            pid = "ARXIV:" + re.sub(r"v\d+$", "", seed["arxiv_id"])
        elif seed["doi"]:
            pid = "DOI:" + seed["doi"]
        else:
            raise ValueError("seed needs an arXiv ID or DOI")
        url = S2 + "/recommendations/v1/papers/forpaper/" + quote(pid, safe=":")
        field = "recommendedPapers"
        params["limit"] = limit
    else:
        url = S2 + "/graph/v1/paper/search/bulk"
        field = "data"
        params["query"] = re.sub(r"[^\w\s]", " ", query)
        params["sort"] = "publicationDate:desc"
        if since:
            params["publicationDateOrYear"] = f"{since}:"
    data = json.loads(fetch(url, **params))
    results = []
    # The bulk endpoint returns up to 1,000 hits in one page and has no limit parameter.
    for paper in data[field][:limit]:
        ext = paper.get("externalIds") or {}
        results.append({
            "s2_id": paper.get("paperId"),
            "arxiv_id": ext.get("ArXiv"),
            "doi": ext.get("DOI"),
            "title": paper.get("title"),
            "abstract": paper.get("abstract"),
            "authors": [a.get("name") for a in paper.get("authors") or [] if a],
            "year": paper.get("year"),
            "venue": paper.get("venue"),
        })
    return results
