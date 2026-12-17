"""Build the static survey only after the whole collection validates."""

import json
from shutil import copyfile

from validate import ROOT, load_keywords, load_papers


def build():
    groups = load_keywords()
    papers = load_papers(groups=groups)
    keywords = json.dumps(groups, ensure_ascii=False)
    data = json.dumps(papers, ensure_ascii=False, separators=(",", ":"))
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    for asset in ("style.css", "survey.js"):
        copyfile(ROOT / asset, output / asset)

    # Opening index.html directly cannot use fetch() for a local JSON file.
    # The root preview loads a classic script. The hosted build uses JSON only.
    local_data = f"window.surveyPapers = {data};\nwindow.surveyKeywords = {keywords};\n"
    (ROOT / "papers.local.js").write_text(local_data, encoding="utf-8")
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    local = '  <script defer src="papers.local.js"></script>\n'
    (output / "index.html").write_text(html.replace(local, ""), encoding="utf-8")
    (output / "keywords.json").write_text(keywords + "\n", encoding="utf-8")
    (output / "papers.json").write_text(data + "\n", encoding="utf-8")
    print(f"Built {len(papers)} papers in {output}")


if __name__ == "__main__":
    build()
