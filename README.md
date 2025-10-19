# Endless Tic Tac Toe Platform

This project delivers the "infinite" tic tac toe experience requested: players join via a lobby, an administrator pairs competitors (including handling byes), and live matches stream to the admin dashboard. The gameplay keeps only the nine most recent moves on the 3×3 grid—when the board fills, the oldest mark disappears, but wins are still detected with traditional tic tac toe rules.

## Prerequisites

- Python 3.10 or later
- A virtual environment is recommended but not required

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Running the server

Start the Socket.IO enabled Flask app:

```bash
python app.py
```

By default the server listens on http://127.0.0.1:5000. You can change the host or port by editing the `socketio.run` call at the bottom of `app.py`.

## Using the application

- **Player lobby:** open `http://127.0.0.1:5000/`. Enter a display name to join the lobby. Once the admin matches you, you will see the opponent name, turn order, board updates, and match results (including byes).
- **Admin dashboard:** open `http://127.0.0.1:5000/admin`. This view shows the QR code for onboarding (when no matches have run yet), the lobby count, waiting players, active matches, and the list of completed matches with winners. Use the “1v1マッチ開始” button to pair players. Click a match in the list to watch it live.

All text presented to end users is in simple Japanese per the requirement, while code comments remain in English.

## Running tests

Automated tests cover the endless-board mechanics and matchmaking flow:

```bash
python -m unittest discover
```

## Project structure

```
app.py              # Flask + Socket.IO server coordinating players, admin, and matches
static/             # Front-end assets (CSS, JS, SVG)
templates/          # Player and admin HTML templates
tests/              # Unit tests for board logic and matchmaking
```

Enjoy hosting your endless tic tac toe battles!
