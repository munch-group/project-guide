# project-guide

Documentation only: a Quarto book (`_quarto.yml`, `index.qmd`, `guides/`)
for students and postdocs in the group. README.md, "Keeping it current",
lists what must trigger an update and how pages are dated.

- Never `git push`; Kasper pushes (`walls push main`).
- Set a page's `verified:` date only after checking the whole page against
  the current setup (templates' READMEs, the cluster).
- Don't repeat template documentation: link to the template's README.
- GenomeDK facts go on guides/genomedk.qmd; mark unchecked ones
  *(to confirm)*. Check what you can on the cluster itself (`sinfo`).
- Render with `pixi exec --spec "quarto>=1.7" quarto render --to html` and
  fix warnings before committing.
