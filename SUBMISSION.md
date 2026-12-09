# Submission checklist

The assignment asks for four screenshots, the public URL, and a short written
explanation. Collect them while the app and the tunnel are both running.

## 1. Screenshots

Save them in `screenshots/` with these names:

| File | What must be visible |
|------|----------------------|
| `01-app-running-terminal.png` | The terminal running `python app/app.py` — the `Running on http://127.0.0.1:5000` / `Running on http://0.0.0.0:5000` lines |
| `02-localhost-homepage.png` | The browser on `http://localhost:5000` with the welcome message, address bar included |
| `03-ngrok-public-url.png` | The browser on the `https://....ngrok-free.app` URL showing the same page, address bar included |
| `04-ngrok-terminal-tunnel.png` | The ngrok terminal screen with `Session Status: online` and the `Forwarding` line |

Extras worth adding if you have them:

| File | What it shows |
|------|---------------|
| `05-about-endpoint.png` | `/about` over the public URL |
| `06-ngrok-inspector.png` | http://localhost:4040 listing incoming requests |
| `07-private-ip.png` | The app opened over `http://<private-ip>:5000`, ideally from a phone |

macOS: `Cmd+Shift+4` then drag, or `Cmd+Shift+5` for a window.

## 2. Public URL

Write the live forwarding URL into `REPORT.md` (Task 5) and into whatever form
or email the course uses. Note that it dies when the tunnel stops, so submit
soon after capturing it, or keep the tunnel up until the instructor has checked.

## 3. Written explanation

The section **"How ngrok makes a locally hosted application accessible over the
internet"** at the end of `REPORT.md` is the explanation to submit. Read it once
and change anything that does not match what you actually saw.

## 4. Fill in the blanks

`REPORT.md` has `_<FILL IN: ...>_` markers for the parts only you can supply:
your name and date, the ngrok install/verify output, the public URL, who you
shared it with, and the Task 6 before/after URLs. Replace every one of them.

## 5. What to hand over

Either:

- a ZIP of this folder **without** `.venv/` (it is already in `.gitignore`), or
- `REPORT.md` exported to PDF plus the `screenshots/` folder, if the course wants
  a single document.

```bash
cd ..
zip -r flask-localhost-ngrok-submission.zip flask-localhost-ngrok -x "*/.venv/*" "*/__pycache__/*"
```

## 6. Never submit

- Your ngrok authtoken, or a screenshot that shows it.
- The `.venv/` directory.
