#!/usr/bin/env bash
# Event Label Studio - Linux launcher.
#
# Starts the Flask back end and the Vite dev server together, opens the browser
# once the dev server is up, and stops both when you press Ctrl+C or close the
# terminal. Run it from anywhere:  ./run-linux.sh
set -u

# Work from this script's own folder (app/), whatever the caller's cwd is.
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" || exit 1

BACKEND_APP="backend/app.py"
FRONTEND_DIR="frontend"
BACKEND_PORT=5050
FRONTEND_URL="http://127.0.0.1:5173"

die() {
    echo "[ERROR] $1"
    shift
    for line in "$@"; do echo "        $line"; done
    # Keep the window open when the script was double-clicked from a file manager.
    if [ -t 0 ]; then read -r -p "Press Enter to close..." _; fi
    exit 1
}

# ---- Python interpreter -----------------------------------------------------
# Resolution order: user-set $PYTHON_EXE  ->  the project's conda env
# (eventcamera-blender)  ->  python3 / python on PATH. The conda-env check fixes
# the common case where PATH `python` is some other install missing the deps.
if [ -z "${PYTHON_EXE:-}" ]; then
    for base in "$HOME/miniconda3" "$HOME/anaconda3" "$HOME/miniforge3" \
                "$HOME/mambaforge" "$HOME/.conda" "/opt/conda"; do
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
# backend cannot bind port 5050. Distros ship different tools, so try in turn.
stale_pids() {
    # Each tool is tried in turn and only skipped once it has actually produced a
    # PID: an `ss` that is too old for -H, or that cannot see the owning process,
    # must not stop us from falling back to lsof / fuser.
    local found=""
    if command -v ss >/dev/null 2>&1; then
        found="$(ss -lptnH "sport = :$BACKEND_PORT" 2>/dev/null \
            | grep -o 'pid=[0-9]*' | cut -d= -f2 | sort -u)"
    fi
    if [ -z "$found" ] && command -v lsof >/dev/null 2>&1; then
        found="$(lsof -ti "tcp:$BACKEND_PORT" -sTCP:LISTEN 2>/dev/null)"
    fi
    if [ -z "$found" ] && command -v fuser >/dev/null 2>&1; then
        found="$(fuser "$BACKEND_PORT/tcp" 2>/dev/null | tr -s ' ' '\n' | grep -E '^[0-9]+$')"
    fi
    [ -n "$found" ] && printf '%s\n' "$found"
    return 0
}

kill_port() {
    # $1 set = announce what is being stopped (startup); unset = quiet (shutdown).
    for pid in $(stale_pids); do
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
    # (q / Ctrl+C / crash) or the terminal is closed.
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

# Open the browser once the dev server has had time to come up. Falls back to
# printing the address on headless machines.
(
    sleep 4
    if command -v xdg-open >/dev/null 2>&1; then
        xdg-open "$FRONTEND_URL" >/dev/null 2>&1
    elif command -v wslview >/dev/null 2>&1; then
        wslview "$FRONTEND_URL" >/dev/null 2>&1
    elif command -v powershell.exe >/dev/null 2>&1; then
        powershell.exe -NoProfile -Command "Start-Process '$FRONTEND_URL'" >/dev/null 2>&1
    else
        echo "[setup] Open $FRONTEND_URL in your browser."
    fi
) &

# The dev server runs in the foreground and keeps this terminal alive.
cd "$FRONTEND_DIR" || exit 1
npm run dev
