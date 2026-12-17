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

## Add a paper

Use [the add-paper skill](.agents/skills/add-paper/SKILL.md) in a Codex session opened at this repository. For example, supply `$add-paper` followed by a paper URL, title, or PDF path. Batches work too.

To add a record manually, copy [paper.template.json](paper.template.json) to `papers/short-name.json`. Use lowercase letters, digits and hyphens. Follow [paper.schema.json](paper.schema.json) and [the Kirin record](papers/kirin.json).

- Keep full author names in order, the publication year, the venue, bare arXiv ID and DOI. Use empty strings for unavailable identifiers and links. Supply at least a paper or PDF link.
- Select exact labels from [keywords.json](keywords.json). Write five self-contained notes covering the task and inputs, motivation, key insight, method and reported results.
- Cite sources anywhere in a note with `[Table 1][tab1]`. Map `tab1` to its URL in that paper’s `references` object. Multiple citations can share a key. Use `{}` when there are none.
- Leave abstracts out of the record. Expanding a row fetches the authors’ text from DataCite by arXiv ID, then tries the DOI through OpenAlex if needed. An internet connection is required for abstracts.

Run `python3 scripts/validate.py` for checks alone, or `python3 scripts/build.py` after each change. The build validates records, duplicate identifiers and reference keys before generating `dist/papers.json`, `dist/keywords.json`, the static site, and `papers.local.js` for local viewing. Keep the generated files out of Git.

## Browse and maintain keywords

Select a tag to restrict the list to papers with that keyword. Multiple selections require **all** the chosen tags. Counts on tags always cover the full collection. The matching paper count also reflects the search and year filters. Select a tag again to remove it or use **Clear filters**.

Click Title, Authors, Venue or Year to sort. Click again to reverse the order. The default is newest first. Authors are sorted by the last word of the first author’s name. On small screens, use **Sort by**.

Edit [keywords.json](keywords.json) to add categories or labels. The site follows their file order. Use a unique label for each keyword and keep every paper’s `keywords` array flat. Update all affected records when renaming or removing a label, then rebuild. The validator rejects unknown and duplicate labels.

## Deployment

[The workflow](.github/workflows/deploy.yml) builds on pushes to `website` or a manual run. Once GitHub Pages is configured to use GitHub Actions, only the contents of `dist/` are deployed. A failed build skips deployment. The private Sites preview is separate from GitHub Pages.
