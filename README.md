# JXE Glory (Compiled Edition)

Free Fire BR Rank Glory automation panel (`cpython-312-x86_64-linux-gnu.so` native compiled binaries).

---

## 1. Configuration (`.env`)

Edit `.env` in this folder to set your Web Port and Web Panel Password:

```env
PORT=25574
WEB_PASSWORD=your_web_password
```

- `PORT`: Port on which the web server runs (e.g. `25573` or `25574`).
- `WEB_PASSWORD`: Password required to unlock the web panel.
- Add your proxies (optional, one per line in JSON list) to `guest_proxies.json`.

---

## 2. VPS Setup & Run Commands (Ubuntu / Debian x86_64, Python 3.12)

> **Requirement:** Linux `x86_64` with **Python 3.12** (`cpython-312-x86_64`).

```bash
# 1. System packages
sudo apt update && sudo apt install -y python3.12 python3.12-venv python3-pip unzip

# 2. Extract & enter folder
unzip akatsu-test.zip -d akatsu && cd akatsu

# 3. Create venv & install dependencies
python3.12 -m venv venv
./venv/bin/pip install -r requirements.txt

# 4. Edit .env (set PORT & WEB_PASSWORD)
nano .env

# 5. Direct Run
ulimit -n 65535
./venv/bin/python3 app.py
```

### Run in Background with PM2 (Recommended on VPS)

```bash
# Install Node + PM2 if not installed
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs
sudo npm install -g pm2

# Start with high file descriptor limit
ulimit -n 65535
pm2 start app.py --name akatsu --interpreter ./venv/bin/python3
pm2 save
```

Useful PM2 commands:
```bash
pm2 logs akatsu --lines 50
pm2 restart akatsu --update-env
pm2 stop akatsu
```

---

## 3. Termux Commands (Android)

> **Important Note:** The `.so` modules in this package are compiled natively for **Linux `x86_64` + Python 3.12 (`cpython-312-x86_64-linux-gnu.so`)**.
> Standard Android phones are **ARM64 (`aarch64`)**, so native Termux `python app.py` cannot load `x86_64` `.so` binaries directly.
> If running on an `x86_64` environment or inside `proot-distro` Ubuntu (`x86_64` emulated / `x86_64` device):

```bash
# Update Termux & install packages
pkg update -y && pkg upgrade -y
pkg install -y python git unzip clang openssl libffi

# Create venv & install dependencies
python -m venv venv
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

# Run
python app.py
```

*(If your phone is `aarch64` ARM64 and you want native speed without `x86_64` emulation, run on a Linux `x86_64` VPS with Python 3.12.)*

---

## 4. API Endpoints

Protected endpoints require `X-API-Key` header (configure in panel API Keys tab) or web session cookie:

```text
POST /api/v1/launch
GET  /api/v1/info
POST /api/v1/stop
```

Launch body example:

```json
{"guild_id":"1234567890","count":4,"region":"BD"}
```
