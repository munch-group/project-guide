# Project guide

Practical information for students and postdocs starting a reproducible
research project in the group: laptop and GenomeDK cluster setup, creating
a project from the munch-group project template, daily routines, workflows
of analysis modules, notebooks, Quarto, git and Claude Code. Published at
https://munch-group.github.io/project-guide/.

Render it locally with `pixi exec --spec "quarto>=1.7" quarto render --to html`
(or `quarto preview` while editing).

## Keeping it current

The guide describes a setup that changes: the templates, the modules, the
cluster. Three things keep it from going stale:

1. **Verified dates.** Every page's front matter has `verified: YYYY-MM-DD`,
   shown at its top. Set it when you have checked the whole page against
   the current setup (not when you fixed a typo). The weekly CI lists pages
   older than six months (`tools/check-verified.py`).
2. **Weekly CI** (`.github/workflows/check.yml`): renders the guide, checks
   its links, and creates a repository from each template with the commands
   the guide gives, running its checks. A red run means a page or a
   template needs attention.
3. **Change triggers.** Update the guide in the same piece of work as any
   of these changes:
   - a template's layout, questions, pixi tasks, or creation commands
     (pages: Start your project, Start a Python library, Daily routines,
     Workflows, Notebooks, Quarto, Templates and modules);
   - the release or template-update procedure (Daily routines);
   - a new, renamed or retired module (Templates and modules);
   - how Claude Code, walls boxes or the munch-group-setup skill are used
     (Claude Code);
   - GenomeDK changes: partitions, login, storage, backup (GenomeDK facts,
     Working on the cluster);
   - laptop software: VS Code extensions, pixi installation, VPN (Laptop
     setup, Cluster access).

The templates' own READMEs are their documentation; the guide links to them
rather than repeating them. GenomeDK's documentation
(https://genome.au.dk/docs/) is the authority on the cluster; "GenomeDK
facts" collects what the guide relies on, with items still to confirm
marked *(to confirm)*.

Readers can report problems with "Report an issue" or propose changes with
"Edit this page" in the sidebar.
