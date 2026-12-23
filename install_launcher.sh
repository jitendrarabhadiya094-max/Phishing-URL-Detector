#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
DESKTOP_DIR="$(xdg-user-dir DESKTOP)"
APP_DIR="$HOME/.local/share/applications"

mkdir -p "$APP_DIR"

cat > "$APP_DIR/Phishing-URL-Detector.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=GUJJU CYBERX - Phishing URL Detector
Comment=Launch Phishing URL Detector Dashboard
Exec=$PROJECT_DIR/run.sh
Path=$PROJECT_DIR
Terminal=true
Categories=Development;
EOF

chmod +x "$APP_DIR/Phishing-URL-Detector.desktop"

if [ -d "$DESKTOP_DIR" ]; then
    cp "$APP_DIR/Phishing-URL-Detector.desktop" "$DESKTOP_DIR/"
    chmod +x "$DESKTOP_DIR/Phishing-URL-Detector.desktop"
fi

gio set "$APP_DIR/Phishing-URL-Detector.desktop" metadata::trusted true 2>/dev/null || true
gio set "$DESKTOP_DIR/Phishing-URL-Detector.desktop" metadata::trusted true 2>/dev/null || true

echo "GUJJU CYBERX Launcher installed successfully!"
echo "Double-click the Desktop icon to launch the application."
