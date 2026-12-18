# Species 3D literature survey

Each file in [papers/](papers/) describes one paper. The filename provides its key. The website and the paper collection are independent of the research repository.

## Build locally

Use Python 3.10 or newer. From the website root, set up the one build dependency and generate the site.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install jsonschema==4.26.0
python3 scripts/build.py
```

Open [index.html](index.html) directly after building. For the same HTTP layout as the hosted site, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist` and visit [localhost](http://127.0.0.1:8000/).

## Discover papers

Open this repository in Codex and use [`$discover-papers`](.agents/skills/discover-papers/SKILL.md). For example, ask it to find recent work on general 3D asset creation and animal motion. It generates queries from [keywords.json](keywords.json) and existing papers, searches arXiv and Semantic Scholar, requests related papers, and screens new titles and abstracts.

The [review inbox](candidates/README.md) contains one Markdown report per day with shortlisted papers. Commit the daily reports to share decisions. The search is manual and runs locally. An optional local `S2_API_KEY` environment variable can be used for Semantic Scholar. No GitHub secrets or scheduled jobs are needed.

For retrieval alone, run the following in the build environment. Output goes to the terminal. The script sends search phrases and selected seed identifiers to the services.

```sh
python3 scripts/discover.py search "3D asset generation" "animal pose estimation" --seed kirin --limit 10
python3 scripts/discover.py check
```

`search` emits one JSON line per unseen result. Progress and errors go to stderr. A nonzero exit can indicate a partial scan with usable results. Use `--source arxiv` or `--source s2` to limit keyword searches. `--seed` separately requests Semantic Scholar recommendations. `--since YYYY-MM-DD` applies only to keyword searches. See the skill for screening and appending decisions.

Run `python3 -m unittest discover -s tests` for offline discovery checks.

## Add a paper

Use [the add-paper skill](.agents/skills/add-paper/SKILL.md) in a Codex session opened at this repository. For example, supply `$add-paper` followed by a paper URL, title, or PDF path. Batches work too.

To add a record manually, copy [paper.template.json](paper.template.json) to `papers/short-name.json`. Use lowercase letters, digits and hyphens. Follow [paper.schema.json](paper.schema.json) and [the Kirin record](papers/kirin.json).

- Keep full author names in order, the publication year, the venue, bare arXiv ID and DOI. Use empty strings for unavailable identifiers and links. Supply at least a paper or PDF link.
- Set `date_added` to the local date (`YYYY-MM-DD`) when the paper first joins `papers/`. Preserve it on edits. `$add-paper` fills it in for new papers.
- Select exact labels from [keywords.json](keywords.json). Write five self-contained notes covering the task and inputs, motivation, key insight, method and reported results.
- Cite sources anywhere in a note with `[Table 1][tab1]`. Map `tab1` to its URL in that paper’s `references` object. Multiple citations can share a key. Use `{}` when there are none.
- Leave abstracts out of the record. Expanding a row fetches the authors’ text from DataCite by arXiv ID, then tries the DOI through OpenAlex if needed. An internet connection is required for abstracts.

Run `python3 scripts/validate.py` for checks alone, or `python3 scripts/build.py` after each change. The build validates records, duplicate identifiers and reference keys before generating `dist/papers.json`, `dist/keywords.json`, the static site, and `papers.local.js` for local viewing. Keep the generated files out of Git.

## Browse and maintain keywords

Select a tag to restrict the list to papers with that keyword. Multiple selections require **all** the chosen tags. Counts on tags always cover the full collection. The matching paper count also reflects the search and year filters. Select a tag again to remove it or use **Clear filters**.

Click Title, Authors, Venue, Year or Date Added to sort. Click again to reverse the order. The default is newest publication year first. **Date Added** shows the most recent additions first, with same-day papers ordered by title. Authors are sorted by the last word of the first author’s name. On small screens, use **Sort by**.

Edit [keywords.json](keywords.json) to add categories or labels. The site follows their file order. Use a unique label for each keyword and keep every paper’s `keywords` array flat. Update all affected records when renaming or removing a label, then rebuild. The validator rejects unknown and duplicate labels.

## Deployment

[The workflow](.github/workflows/deploy.yml) builds on pushes to `website` or a manual run. Once GitHub Pages is configured to use GitHub Actions, only the contents of `dist/` are deployed. A failed build skips deployment. The private Sites preview is separate from GitHub Pages.
