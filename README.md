# england-flood-warnings

A tiny Git scraper for current flood warnings from the Environment Agency.
Warnings that are no longer in force are excluded; Git history records changes
to the remaining snapshot in `data/latest.json`.

Run locally with `python scrape.py`. Run tests with
`python -m unittest discover -s tests -v`. GitHub Actions refreshes the
snapshot every six hours and can also be started manually.

Source: [Environment Agency flood monitoring API](https://environment.data.gov.uk/flood-monitoring/doc/reference).
Data is published under the Open Government Licence.
