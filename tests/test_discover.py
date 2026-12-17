"""Offline checks for discovery, with no writes to the real collection."""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import discover
import sources

TITLE = "Mesh | Motion [3D]"
ARXIV = b"""<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>https://arxiv.org/abs/2501.12345v2</id><title>Mesh | Motion [3D]</title>
<summary>Private screening text</summary><published>2025-01-02</published></entry>
</feed>"""
HIT = {"id": "2501.12345", "arxiv_id": "2501.12345", "title": TITLE, "doi": "10.1000/ABC"}
REVIEW = {"id": HIT["id"], "keywords": ["Rigging"], "relevance": "Relevant",
          "summary": "A model infers joints from a mesh.", "why": "It automates rigging."}


class DiscoveryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.results = self.root / "results"
        self.reports = self.root / "candidates"
        self.context = patch.multiple(discover, ROOT=self.root, REPORTS=self.reports)
        self.context.start()
        self.addCleanup(self.context.stop)

    def command(self, *args, stdin=None):
        out, err = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["discover", *args]), redirect_stdout(out), redirect_stderr(err):
            with patch.object(sys, "stdin", io.StringIO(json.dumps(stdin))):
                discover.main()
        return out.getvalue()

    def submit(self, hits, reviews, day="2026-12-17"):
        self.results.write_text("".join(json.dumps(p) + "\n" for p in hits))
        self.command("shortlist", str(self.results), "--date", day, stdin=reviews)
        return self.reports / day / "README.md"

    def test_search_merges_identifiers_and_skips_known_aliases(self):
        doi = {"paperId": "a" * 40, "title": "Updated title", "externalIds": {"DOI": HIT["doi"]}}
        bridge = dict(doi, externalIds={"ArXiv": HIT["arxiv_id"], "DOI": HIT["doi"]})
        replies = [ARXIV, json.dumps({"data": [doi]}), json.dumps({"recommendedPapers": [bridge]})]
        with patch.object(sources, "fetch", side_effect=replies):
            result = json.loads(self.command("search", "mesh motion", "--seed", "kirin"))
        self.assertEqual(result["id"], HIT["id"])
        self.assertEqual(result["doi"], HIT["doi"])
        self.assertEqual(len(result["sources"]), 3)
        self.assertFalse(list(discover.unseen([dict(result, source="test")], {("doi", "10.1000/abc")})))

    def test_partial_search_retains_other_results(self):
        with patch.object(sources, "fetch", side_effect=[ARXIV, OSError("offline")]):
            out = io.StringIO()
            with patch.object(sys, "argv", ["discover", "search", "mesh"]), redirect_stdout(out):
                with redirect_stderr(io.StringIO()), self.assertRaisesRegex(SystemExit, "Incomplete scan"):
                    discover.main()
            self.assertEqual(json.loads(out.getvalue())["title"], TITLE)

    def test_same_day_append_and_later_deduplication(self):
        second = {"id": "10.2000/second", "doi": "10.2000/second", "title": "Another mesh"}
        path = self.submit([dict(HIT, abstract="Private screening text"), second], [REVIEW])
        day_one = path.read_text().replace("Pending", "Rejected")
        self.assertNotIn("Private screening text", day_one)
        self.assertNotIn(second["title"], day_one)
        path.write_text(day_one)
        self.submit([HIT, second], [REVIEW, dict(REVIEW, id=second["id"])])
        self.assertEqual([d for _, d in discover.rows(path)], ["Rejected", "Pending"])
        for change in ({"arxiv_id": "2501.12345v3"}, {"doi": "10.1000/abc"}, {"title": "MESH motion 3d"}):
            match = dict(second, id="10.3000/new", doi="10.3000/new", title="Different title")
            match.update(change)
            later = self.submit([match], [dict(REVIEW, id=match["id"])], "2026-12-18")
            self.assertFalse(later.exists())
        path.write_text(path.read_text().replace("\n| 2 |", "\n\n| 2 |"))
        with self.assertRaises(ValueError):
            self.command("check")

    def test_invalid_review_writes_nothing(self):
        with self.assertRaises(ValueError):
            self.submit([HIT], [dict(REVIEW, keywords=["Unknown"])])
        self.assertFalse(self.reports.exists())
