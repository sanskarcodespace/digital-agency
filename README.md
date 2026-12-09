# Sanskar Studio

## Local development

From the repository folder, run:

```sh
python3 dev.py --sync
```

Open [localhost:8000](http://localhost:8000) and leave the terminal running. Saving a change refreshes the current page. The optional `--sync` flag checks GitHub every 30 seconds and fast-forwards a clean local `main`. It pauses while you have local changes. Run `python3 dev.py` for local edits only, or add `--port 8001` to use another port. Press Control+C to stop.

Edit `content.py` for service and industry copy, `build.py` for page templates, and the CSS, JavaScript or images in `dist/` for presentation. The preview rebuilds templates temporarily and also detects direct edits to `dist/`. To save generated HTML for publishing after editing a template or its content, run `python3 build.py` from the repository root. This regenerates the HTML files in `dist/`.
