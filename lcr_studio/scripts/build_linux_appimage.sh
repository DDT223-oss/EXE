#!/usr/bin/env bash
set -e
pyinstaller --noconfirm --onefile --windowed --name LCR-Studio lcr_studio/main.py
