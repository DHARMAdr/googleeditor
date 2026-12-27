@echo off
title Google Editor (Portable)
echo Unblocking downloaded files for Windows WebView2...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-ChildItem -LiteralPath '%~dp0' -Recurse -File | Unblock-File -ErrorAction SilentlyContinue"
start "" "%~dp0GoogleEditor.exe"
