# Candidate review

Each scan that finds papers for review adds them to `YYYY-MM-DD/README.md` using the local date. Multiple scans on the same day share one report. See [discovery instructions](../README.md#discover-papers) to run a scan.

## Review a paper

Follow the paper link, read the summary and relevance note, then edit the **Decision** cell. Submit your edits through Git or a pull request.

| Decision | Meaning |
|---|---|
| Pending | Awaiting review or deferred |
| Accepted | Approved for a full reading and a survey record |
| Rejected | Reviewed and excluded from future shortlists |
| Added | Verified in the built survey |

Keep the table heading, columns, links and row numbers intact. Keep rows together with no blank lines between them. Leave rejected rows in place. Run `python3 scripts/discover.py check` to check the review history.

To ingest a batch, ask Codex to use `$discover-papers` to process Accepted entries for a specific date. It uses [add-paper](../.agents/skills/add-paper/SKILL.md) to read each full paper and verify its record before marking it Added.

The scanner checks all four decisions and all published records. It compares arXiv IDs across versions, DOIs, Semantic Scholar IDs and normalized titles. Unselected search results stay out of Git and can be reconsidered later. Everyone with repository access can read these reports. Only papers from [papers/](../papers/) appear on the website.
