#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR" || exit 1

if [ ! -f "venv/bin/python" ]; then
    zenity --error --text="Virtual environment not found."
    exit 1
fi

(sleep 3 && xdg-open http://127.0.0.1:5000) &

exec venv/bin/python app.py
