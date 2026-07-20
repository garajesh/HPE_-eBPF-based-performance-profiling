#!/bin/bash

Xvfb :99 -screen 0 1024x768x16 &

export DISPLAY=:99

x11vnc -display :99 -nopw -listen 0.0.0.0 -xkb &

/usr/share/novnc/utils/novnc_proxy --vnc localhost:5900 &

python app.py
