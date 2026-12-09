# Host a Python Web Application Locally and Expose It Using ngrok

Ostad DevOps assignment by **M. Ataur Rahman**. A small Flask application that runs on `localhost:5000` and is published to the
internet through an ngrok tunnel. Built for the assignment
*"Host a Python Web Application Locally and Expose It Using ngrok"*.

## Contents

| Path | What it is |
|------|------------|
| `app/app.py` | The Flask application (`/`, `/about`, `/health`) |
| `app/requirements.txt` | Python dependencies |
| `scripts/run-app.sh` | Creates the venv if needed and starts the app |
| `scripts/run-ngrok.sh` | Opens the ngrok tunnel to port 5000 |
| `scripts/smoke-test.sh` | Checks every endpoint over localhost, private IP, public URL |
| `REPORT.md` | The written answers + explanation to submit |
| `screenshots/` | The required screenshots (see below) |

## Submission evidence (check the `screenshots/` folder)

| File | Shows |
|------|-------|
| `screenshots/01-app-running-terminal.png` | Python app running in the terminal |
| `screenshots/02-app-localhost-browser.png` | App opened on localhost:5000 |
| `screenshots/03-app-ngrok-public-url-browser.png` | App opened on the ngrok public URL |
| `screenshots/04-ngrok-terminal-active-tunnel.png` | ngrok terminal with the active tunnel |
| `screenshots/05-about-endpoint-localhost.png` | `/about` endpoint (extra) |
| `screenshots/06-ngrok-inspector-requests.png` | ngrok inspector showing requests through the tunnel (extra) |
| `screenshots/07-public-url-on-phone.jpg` | Public URL opened on a phone (extra) |
| `screenshots/08-app-stopped-ERR_NGROK_8012.jpg` | Task 6: ngrok error after the app is stopped (extra) |
| `screenshots/09-about-endpoint-ngrok-public-url.png` | `/about` opened on the ngrok public URL (extra) |
| `screenshots/10-tunnel-stopped-ERR_NGROK_3200.png` | Task 6: ngrok error after the tunnel is stopped (extra) |

Public URL used: https://9c80-2406-2d40-f46-8b08-1415-c8ef-18c-256.ngrok-free.app
(free ngrok URL, live only while the tunnel runs; it changed after the Task 6 restart test, see `REPORT.md`).

Written explanation of how ngrok works: last section of [`REPORT.md`](REPORT.md).

## Endpoints

| Method | Path | Response |
|--------|------|----------|
| GET | `/` | Homepage with the welcome message |
| GET | `/about` | Application info (name, version, stack, endpoints) |
| GET | `/health` | `{"status":"ok", ...}` JSON, handy for `curl` |

## Task 1 — Prepare the environment

```bash
python3 --version
pip3 --version
cd flask-localhost-ngrok
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
```

## Task 2 — Set up and run the app

```bash
pip install -r app/requirements.txt
python app/app.py
```

The app listens on port **5000** and binds to `0.0.0.0`, so it answers on
localhost, on the machine's private IP, and through ngrok.

Shortcut that does the venv, install and run in one step:

```bash
./scripts/run-app.sh
```

Optional — put your name on the pages:

```bash
STUDENT_NAME="M. Ataur Rahman" ./scripts/run-app.sh
```

## Task 3 — Access through localhost and private IP

Open in the browser:

- http://localhost:5000
- http://localhost:5000/about

Find the private IP:

```bash
# macOS
ipconfig getifaddr en0
# Linux
hostname -I
# Windows
ipconfig
```

Then open `http://<PRIVATE_IP>:5000` from the same machine, and from a phone or
laptop on the same Wi-Fi.

Check from the terminal:

```bash
curl -i http://localhost:5000/
curl -s http://localhost:5000/health
curl -s http://192.168.1.75:5000/health    # replace with your own private IP
```

## Task 4 — Install and configure ngrok

1. Sign up at https://dashboard.ngrok.com/signup
2. Install it:

```bash
# macOS
brew install ngrok
# Linux (snap)
sudo snap install ngrok
# Windows (winget)
winget install ngrok.ngrok
```

3. Copy the authtoken from https://dashboard.ngrok.com/get-started/your-authtoken
   and register it once:

```bash
ngrok config add-authtoken <YOUR_AUTHTOKEN>
```

4. Verify:

```bash
ngrok version
ngrok config check
```

> The authtoken is a secret. Keep it out of git, screenshots and chat.

## Task 5 — Expose the app to the internet

Terminal 1:

```bash
./scripts/run-app.sh
```

Terminal 2:

```bash
./scripts/run-ngrok.sh      # same as: ngrok http 5000
```

ngrok prints a forwarding line like:

```
Forwarding   https://<random-id>.ngrok-free.app -> http://localhost:5000
```

That HTTPS address is the **public URL**. Open it in the browser, add `/about`,
and send it to someone on another network or on mobile data so they can load it
too.

Check it from the terminal:

```bash
curl -s https://<random-id>.ngrok-free.app/health
./scripts/smoke-test.sh https://<random-id>.ngrok-free.app
```

The ngrok web inspector on http://localhost:4040 shows every request that comes
through the tunnel — useful proof that traffic is arriving.

## Task 6 — Testing and troubleshooting

| Step | What to do | Expected result |
|------|-----------|-----------------|
| 1 | Stop the Flask app (Ctrl+C), keep ngrok running, reload the public URL | ngrok error page **ERR_NGROK_8012** — the tunnel is up but nothing is listening on port 5000 |
| 2 | Start the app again, reload | Page loads again on the same public URL |
| 3 | Stop the ngrok tunnel (Ctrl+C), reload the public URL | **ERR_NGROK_3200 / tunnel not found** — the address no longer exists |
| 4 | Start `ngrok http 5000` again | A tunnel is up again, but with a **different random URL** on the free plan |
| 5 | Compare the two URLs | They differ. A static address needs a reserved domain (`ngrok http --domain=...`) or a paid plan |

Record the before/after URLs in `REPORT.md`.

### Common problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Address already in use` | Something else holds port 5000 | `lsof -i :5000` then kill it, or run with `PORT=5001` and tunnel 5001 |
| macOS gives port 5000 to AirPlay | AirPlay Receiver | System Settings → General → AirDrop & Handoff → turn off AirPlay Receiver, or use another port |
| Private IP works for you but not for a phone | Firewall, or client on another network | Allow inbound 5000, confirm both devices are on the same Wi-Fi |
| `ERR_NGROK_4018` | authtoken not set | `ngrok config add-authtoken <YOUR_AUTHTOKEN>` |
| ngrok browser warning page | Free-plan interstitial | Click *Visit Site*, or send `ngrok-skip-browser-warning: true` as a header |

## localhost vs private IP vs public URL

| | Address looks like | Who can reach it | Travels over |
|---|---|---|---|
| **localhost** | `http://localhost:5000`, `127.0.0.1` | only this machine | the loopback interface, never the network card |
| **Private IP** | `http://192.168.1.75:5000` | any device on the same LAN/Wi-Fi | your local network; these ranges are not routable on the internet |
| **Public URL (ngrok)** | `https://<id>.ngrok-free.app` | anyone on the internet | ngrok's edge server, then down the outbound tunnel to your machine |

## Clean up

```bash
# Ctrl+C in both terminals, then:
deactivate
```
