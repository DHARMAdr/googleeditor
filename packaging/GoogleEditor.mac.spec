# -*- mode: python ; coding: utf-8 -*-
"""
GoogleEditor.mac.spec - PyInstaller macOS standalone app bundle recipe (GoogleEditor.app).
"""

import os
from PyInstaller.utils.hooks import collect_all

ROOT = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = [
    (os.path.join(ROOT, "shortsforge", "app", "static"), "shortsforge/app/static"),
    (os.path.join(ROOT, "shortsforge", "games"), "shortsforge/games"),
    (os.path.join(ROOT, "shortsforge", "viral_profile.json"), "shortsforge"),
]
binaries, hiddenimports = [], []

for package in ("faster_whisper", "ctranslate2", "av", "onnxruntime", "tokenizers",
                "huggingface_hub", "cv2", "webview", "yt_dlp", "numpy", "segno", "spellchecker"):
    try:
        pkg_datas, pkg_binaries, pkg_hidden = collect_all(package)
        datas += pkg_datas
        binaries += pkg_binaries
        hiddenimports += pkg_hidden
    except Exception as error:
        print(f"[spec] skipped {package}: {error}")

hiddenimports += ["PIL", "PIL.Image", "shortsforge.cli", "shortsforge.pipeline", "shortsforge.calibrate",
                  "shortsforge.learn_profile", "shortsforge.llm"]

a = Analysis(
    [os.path.join(ROOT, "googleeditor_app.py")],
    pathex=[ROOT],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    excludes=["tkinter", "matplotlib", "pandas", "scipy", "PyQt5", "PyQt6", "PySide2", "PySide6",
              "IPython", "notebook", "pytest"],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="GoogleEditor", console=False, upx=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name="GoogleEditor")

icns = os.path.join(ROOT, "packaging", "icon.icns")
app = BUNDLE(
    coll,
    name="GoogleEditor.app",
    icon=icns if os.path.exists(icns) else None,
    bundle_identifier="com.dharmadr.googleeditor",
    info_plist={
        "CFBundleName": "Google Editor",
        "CFBundleDisplayName": "Google Editor",
        "NSHighResolutionCapable": True,
        "NSMicrophoneUsageDescription": "Google Editor uses the microphone only for voice typing and Forge commands.",
        "LSMinimumSystemVersion": "12.0",
    },
)
