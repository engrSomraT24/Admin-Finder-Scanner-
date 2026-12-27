# X2.0 HacKbar Finder

**SIGMA TEAM — X2.0 MISSION · Cyber Security & Ethical Hacking Group · ★ Save Bangladesh ★**

Developer: **Md Somrat Hossian**

Consent-gated column-count and Union-statement scanner for authorized SQL
injection auditing. Packaged as an Android APK via Buildozer/Kivy.

> **Legal notice:** Use only against systems you own or have explicit written
> permission to test. Unauthorized use is illegal under Bangladesh's Cyber
> Security Act 2023 and equivalent laws elsewhere.

## Features

- Simple mode and cumulative mode
- Nine Union Statement templates
- Auto-browse URL display
- Per-pattern progress resume
- Filter modes: Hits+Errors, Hits only, All
- Live log, Findings tab, progress bar, summary bar, Stop button
- Team / About popup with banner and `Dev : Md Somrat Hossian`
- CLI on desktop, Kivy UI on Android

## Desktop CLI

```bash
pip install -r requirements.txt
python main.py --url "http://localhost:8080/index.php?id=1+ORDER+BY+{}--+-" \
    --consent I-OWN-THIS-TARGET --mode simple --verbose
