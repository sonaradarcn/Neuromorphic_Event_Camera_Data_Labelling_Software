#!/usr/bin/env bash
# Event Label Studio - macOS launcher.
#
# Double-click this file in Finder (it opens in Terminal), or run it from a
# terminal:  ./run-macos.command
#
# It starts the Flask back end and the Vite dev server together, opens the
# browser once the dev server is up, and stops both when you press Ctrl+C or
# close the window.
#
# Written for the bash 3.2 that ships with macOS, so it avoids newer syntax.
set -u

# Work from this script's own folder (app/). Finder launches .command files with
# the home folder as the working directory, so this line is what makes
# double-clicking work.
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" || exit 1

BACKEND_APP="backend/app.py"
FRONTEND_DIR="frontend"
BACKEND_PORT=5050
FRONTEND_URL="http://127.0.0.1:5173"

die() {
    echo "[ERROR] $1"
    shift
    for line in "$@"; do echo "        $line"; done
    # Keep the Terminal window readable when the script was double-clicked.
    if [ -t 0 ]; then read -r -p "Press Enter to close..." _; fi
    exit 1
}

# ---- Python interpreter -----------------------------------------------------
# Resolution order: user-set $PYTHON_EXE  ->  the project's conda env
# (eventcamera-blender)  ->  python3 / python on PATH. The conda-env check fixes
# the common case where PATH `python` is some other install missing the deps.
if [ -z "${PYTHON_EXE:-}" ]; then
    for base in "$HOME/miniconda3" "$HOME/anaconda3" "$HOME/opt/anaconda3" \
                "$HOME/opt/miniconda3" "$HOME/miniforge3" "$HOME/mambaforge" \
                "$HOME/.conda" "/opt/homebrew/Caskroom/miniconda/base" \
                "/usr/local/Caskroom/miniconda/base" "/opt/miniconda3" "/opt/anaconda3"; do
        if [ -x "$base/envs/eventcamera-blender/bin/python" ]; then
            PYTHON_EXE="$base/envs/eventcamera-blender/bin/python"
            break
        fi
    done
fi
if [ -z "${PYTHON_EXE:-}" ]; then PYTHON_EXE="$(command -v python3 2>/dev/null || true)"; fi
if [ -z "${PYTHON_EXE:-}" ]; then PYTHON_EXE="$(command -v python 2>/dev/null || true)"; fi
if [ -z "${PYTHON_EXE:-}" ]; then
    die "Python not found." \
        "Create the conda env:  conda env create -f environment.yml" \
        "or set a specific interpreter:  export PYTHON_EXE=/path/to/python"
fi
echo "[setup] Using Python: $PYTHON_EXE"

command -v npm >/dev/null 2>&1 || die "npm not found in PATH. Install Node.js first."

# ---- Free the back-end port -------------------------------------------------
# Stop a stale backend left over from a previous session, otherwise the new
# backend cannot bind port 5050. lsof ships with macOS.
kill_port() {
    # $1 set = announce what is being stopped (startup); unset = quiet (shutdown).
    for pid in $(lsof -ti "tcp:$BACKEND_PORT" -sTCP:LISTEN 2>/dev/null); do
        if [ -n "${1:-}" ]; then
            echo "[setup] Stopping stale backend on port $BACKEND_PORT (PID $pid)..."
        fi
        kill "$pid" 2>/dev/null || true
    done
}

kill_port announce

# ---- First run: install front-end dependencies ------------------------------
# Check for the vite launcher itself, not just node_modules: a node_modules tree
# installed on another OS exists but cannot run.
if [ ! -x "$FRONTEND_DIR/node_modules/.bin/vite" ]; then
    echo "[setup] First run: installing frontend dependencies..."
    ( cd "$FRONTEND_DIR" && npm install ) || die "npm install failed."
fi

# ---- Start ------------------------------------------------------------------
BACKEND_PID=""
cleanup() {
    # Stop the backend instead of leaving it orphaned when the dev server exits
    # (q / Ctrl+C / crash) or the window is closed.
    if [ -n "$BACKEND_PID" ] && kill -0 "$BACKEND_PID" 2>/dev/null; then
        kill "$BACKEND_PID" 2>/dev/null || true
        wait "$BACKEND_PID" 2>/dev/null || true
    fi
    # Backstop, mirroring the Windows launcher: never leave the port held.
    kill_port
}
trap cleanup EXIT INT TERM HUP

echo
echo " ============================================"
echo "  Event Label Studio"
echo "  Backend  : http://127.0.0.1:$BACKEND_PORT"
echo "  Frontend : $FRONTEND_URL"
echo
echo "  PRESS Ctrl+C TO STOP THE WHOLE APP"
echo " ============================================"
echo

"$PYTHON_EXE" "$BACKEND_APP" &
BACKEND_PID=$!

# Open the browser once the dev server has had time to come up.
( sleep 4; open "$FRONTEND_URL" >/dev/null 2>&1 ) &

# The dev server runs in the foreground and keeps this window alive.
cd "$FRONTEND_DIR" || exit 1
npm run dev
