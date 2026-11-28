# abdullahwaheed0112.github.io

Source of my portfolio site: projects, interactive demos and CVs. Plain HTML, CSS and JavaScript with no external libraries.

## Build

```powershell
python build.py
```

`build.py` holds the project text and writes every page. Optional: set `$env:SITE_EMAIL` first to show a contact email.

## Preview locally

```powershell
python -m http.server 8800
```

Open `http://localhost:8800`.

## Demo data

- `assets/data/quickbite.js` and `assets/data/heart.js` were exported by re-running the project notebooks.
- The robot-bin demo is a JavaScript re-implementation of the project's zone rules and movement plans.

## Notes

Project images come from the linked repositories, each under its own licence terms.
