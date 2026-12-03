# slides
All kind of personalised slides

Live site: https://jaamaalxyz.github.io/slides/

## Repository layout

```
index.html                 intro page + table of contents (live links)
<subject>/<topic>.html     one self-contained slide deck per topic
scripts/preview.py         local preview server
scripts/publish.sh         commit + push + wait for deployment
.github/workflows/         GitHub Pages deployment
```

## Workflow: change → review locally → publish

Every push to `main` triggers a Pages deployment, so check visual changes locally first.

1. **Change**: edit a deck, e.g. `chemistry/polymerization.html`.
2. **Review locally**:
   ```bash
   python3 scripts/preview.py chemistry/polymerization.html
   ```
   This opens `http://localhost:8000/...` with caching disabled. After each edit, just
   refresh the browser (Cmd+R). Press `F` for fullscreen, ← / → to move through slides.
   Check the home page with `python3 scripts/preview.py`. Stop the server with Ctrl+C.
3. **Publish** once it looks right:
   ```bash
   scripts/publish.sh "Describe the change"
   ```
   It lists the changed files, asks for confirmation, commits, pushes, and waits for the
   deployment to finish (if the `gh` CLI is installed).

### Adding a new topic
1. Create `<subject>/<topic>.html` (copy an existing deck as a starting point).
2. Add an entry to the table of contents in `index.html`.
3. Preview, then publish.

> This repository uses the SHA-256 object format. The deploy workflow clones the repo with
> plain `git clone` instead of `actions/checkout` for that reason; keep that step.
