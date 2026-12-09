# Assignment Report — Host a Python Web Application Locally and Expose It Using ngrok

**Student:** M. Ataur Rahman
**Course:** Ostad DevOps
**Date:** 9 December 2026
**Machine / OS:** macOS (Darwin), Python 3.14.7
**Project folder:** `devops-projects/flask-localhost-ngrok`

---

## Task 1 — Prepare your environment

| Check | Command | Result |
|-------|---------|--------|
| Python installed | `python3 --version` | `Python 3.14.7` |
| pip installed | `pip3 --version` | present (used to install Flask 3.1.0) |
| Project directory | `mkdir flask-localhost-ngrok` | created |
| Virtual environment | `python3 -m venv .venv` | created |
| Activated | `source .venv/bin/activate` | activated |

## Task 2 — Set up the Python web application

- Framework: **Flask 3.1.0** (`app/requirements.txt`).
- Homepage `/` shows the custom welcome message
  *"Hello from my local Flask app!"* plus the hostname, port and student name.
- `/about` lists the application name, version, stack, purpose, endpoints and port.
- `/health` returns JSON, which makes terminal checks with `curl` easy.
- The app binds `host="0.0.0.0", port=5000`, so port **5000** serves localhost,
  the private IP and the ngrok tunnel at the same time.
- Started with `python app/app.py` (or `./scripts/run-app.sh`).

## Task 3 — Access the application through localhost

Verified with the app running:

```
$ curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/
200
$ curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/about
200
$ curl -s http://localhost:5000/health
{"app":"Flask ngrok Demo","status":"ok","version":"1.0.0"}
```

Private IP of the machine:

```
$ ipconfig getifaddr en0
192.168.1.75
```

Reached over the private IP as well:

```
$ curl -s http://192.168.1.75:5000/health
{"app":"Flask ngrok Demo","status":"ok","version":"1.0.0"}
```

The Flask access log confirms both routes, loopback and LAN:

```
127.0.0.1    - - "GET / HTTP/1.1" 200 -
127.0.0.1    - - "GET /about HTTP/1.1" 200 -
192.168.1.75 - - "GET /health HTTP/1.1" 200 -
```

Browser check: homepage and `/about` both render — see
`screenshots/02-app-localhost-browser.png` and `screenshots/05-about-endpoint-localhost.png`.

## Task 4 — Install and configure ngrok

| Step | Command | Result |
|------|---------|--------|
| Account | https://dashboard.ngrok.com/signup | created |
| Install | `brew install ngrok` | installed at `/opt/homebrew/bin/ngrok` |
| Authtoken | `ngrok config add-authtoken <YOUR_AUTHTOKEN>` | already saved in `~/Library/Application Support/ngrok/ngrok.yml` |
| Verify | `ngrok version` / `ngrok config check` | `ngrok version 3.34.1` · `Valid configuration file at /Users/.../ngrok/ngrok.yml` |

The authtoken itself is deliberately not written down here — it is a secret.

## Task 5 — Expose your application to the internet

```
Terminal 1: ./scripts/run-app.sh      # Flask on port 5000
Terminal 2: ngrok http 5000
```

ngrok forwarding line:

```
Forwarding   https://9c80-2406-2d40-f46-8b08-1415-c8ef-18c-256.ngrok-free.app  ->  http://localhost:5000
```

**Public URL:** https://9c80-2406-2d40-f46-8b08-1415-c8ef-18c-256.ngrok-free.app

(Free-plan URL: it only works while the tunnel is running, and changes on restart.)

| Check | Result |
|-------|--------|
| Public URL opens in my browser | Yes — see `03-app-ngrok-public-url-browser.png` |
| `/about` works over the public URL | Yes — `09-about-endpoint-ngrok-public-url.png` |
| `curl -s <PUBLIC_URL>/health` | `{"app":"Flask ngrok Demo","status":"ok","version":"1.0.0"}` |
| Shared with another person on a different network / mobile data | Opened on my phone (Chrome on Android) through the public URL — `07-public-url-on-phone.jpg` |
| Requests visible in the ngrok inspector at http://localhost:4040 | Yes — `06-ngrok-inspector-requests.png` shows `GET /`, `GET /health` (200) |

Screenshots: `screenshots/01-app-running-terminal.png`, `screenshots/03-app-ngrok-public-url-browser.png`,
`screenshots/04-ngrok-terminal-active-tunnel.png`.

## Task 6 — Testing and troubleshooting

| # | Action | Observed result |
|---|--------|-----------------|
| 1 | Stopped the Flask app, kept ngrok up, reloaded the public URL | ngrok error page **ERR_NGROK_8012** — traffic reached the ngrok agent, but `dial tcp 127.0.0.1:5000: connection refused` (`08-app-stopped-ERR_NGROK_8012.jpg`) |
| 2 | Restarted the app, reloaded | After restarting Flask the same public URL worked again (`/about` loaded, `09-about-endpoint-ngrok-public-url.png`). The tunnel itself never went down, so the URL did not change |
| 3 | Stopped the ngrok tunnel, reloaded the public URL | **ERR_NGROK_3200** — "The endpoint … is offline" (`10-tunnel-stopped-ERR_NGROK_3200.png`). The public address stopped existing |
| 4 | Restarted `ngrok http 5000` | New tunnel came up: `Session Status online`, forwarding to `http://localhost:5000` |
| 5 | Compared URLs | First: `https://9c80-2406-2d40-f46-8b08-1415-c8ef-18c-256.ngrok-free.app` · Second: `https://7412-150-228-135-226.ngrok-free.app` → **changed** |

On the free plan the subdomain is random, so every restart hands out a new URL.
A fixed address requires a reserved domain (`ngrok http --domain=<your>.ngrok-free.app`)
or a paid plan.

### Difference between localhost, private IP and public URL

| | Example | Reachable from | Path the traffic takes |
|---|---|---|---|
| **localhost** | `http://localhost:5000` (`127.0.0.1`) | only this one machine | the loopback interface inside the OS; the packets never leave the computer |
| **Private IP** | `http://192.168.1.75:5000` | any device on the same router / Wi-Fi | the local network. `192.168.x.x`, `10.x.x.x` and `172.16–31.x.x` are reserved for private use and are not routed on the internet |
| **Public URL** | `https://<id>.ngrok-free.app` | anyone on the internet | browser → ngrok's public edge server → the outbound tunnel my `ngrok` process holds open → `localhost:5000` |

## How ngrok makes a locally hosted application accessible over the internet

My laptop sits behind a home router doing NAT, and it has no public IP address of
its own. Nobody on the internet can start a connection towards it, so hosting
normally means opening a port on the router or renting a server.

ngrok turns the problem around. When I run `ngrok http 5000`, the local ngrok
client makes an **outbound** TLS connection to an ngrok edge server in the cloud
and keeps that connection open. Outbound connections are exactly what NAT and
firewalls already allow, so nothing on my router has to change. The edge server
then gives me a public hostname such as `https://abc123.ngrok-free.app` and
starts listening for traffic on it.

When a visitor opens that URL, their request reaches ngrok's edge server, not my
machine. The edge server pushes the request back down the tunnel that is already
open, the local client hands it to `http://localhost:5000`, Flask answers, and
the reply travels the same way back out. From the visitor's side it looks like an
ordinary HTTPS website; from Flask's side it looks like an ordinary local request.

So ngrok gives three things at once: a public DNS name, a TLS certificate for it,
and a reverse tunnel that carries traffic inward over a connection my own machine
opened. The trade-offs are that the tunnel only lives as long as the `ngrok`
process, the free URL changes on every restart, and anyone holding the URL can
reach my app — so it suits demos, webhook testing and sharing work in progress,
not production hosting.
