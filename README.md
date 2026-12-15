# Raspberry Pi Home Lab

A beginner-friendly home lab project built on Raspberry Pi 4 to practise Linux system administration, Python programming, HTTP APIs, and Git.

## Features

- Web dashboard that refreshes every 5 seconds.
- JSON HTTP endpoint at `/status`.
- Records CPU, temperature, and memory every minute and shows a 24-hour chart.
- Reports CPU usage and CPU temperature.
- Reports memory, root filesystem disk usage, and system uptime.
- Returns HTTP 404 for unknown endpoints and HTTP 500 if status collection fails.
- Logs requests and errors.
- Runs automatically at boot as a `systemd` service.

## Technologies

- Raspberry Pi 4
- Debian GNU/Linux 13
- Python 3 (standard library only)
- HTML, CSS, and JavaScript
- systemd
- Git and GitHub

## Run manually

```bash
python3 server.py
```

On a computer on the same network, open:

- Dashboard: `http://<raspberry-pi-ip>:8000/`
- JSON API: `http://<raspberry-pi-ip>:8000/status`

## Run at boot with systemd

Create `/etc/systemd/system/homelab.service`, replacing the user and path with your own:

```ini
[Unit]
Description=Raspberry Pi Home Lab status server
After=network.target

[Service]
User=jason
WorkingDirectory=/home/jason/projects/raspberry-pi-home-lab
ExecStart=/usr/bin/python3 server.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Then enable and start it:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now homelab
```

View the logs:

```bash
journalctl -u homelab -f
```

## Run the tests

```bash
python3 -m unittest -v
```

## Project files

- `server.py` — HTTP server for the dashboard and JSON API.
- `history.py` — stores and reads readings in a SQLite database.
- `index.html` — web dashboard.
- `app.py` — command-line system status report.
- `test_server.py` — automated API tests.

## Find the Raspberry Pi

If the IP address changes, use the hostname instead: `http://raspberrypi.local:8000/`

## Security note

The server has no authentication. Use it only on a trusted home network and do not expose it to the internet.

## Learning outcomes

Linux commands and services, Python file and system operations, HTTP request handling, JSON responses, SSH authentication, automated testing, and Git version control.

## Future improvements

- Add a test for the CPU temperature field.
- Move code shared by `app.py` and `server.py` into one module.
