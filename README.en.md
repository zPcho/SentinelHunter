<div align="center">

<img src="assets/icon.png" width="120" alt="SentinelHunter">

# SentinelHunter

**Find keyloggers, trojans and programs hiding in Windows. Free and fully offline.**

[![Latest release](https://img.shields.io/github/v/release/AlejandroMayorca/SentinelHunter?label=version&color=4CC9F0&style=for-the-badge)](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/AlejandroMayorca/SentinelHunter/total?label=downloads&color=0369A1&style=for-the-badge)](https://github.com/AlejandroMayorca/SentinelHunter/releases)
![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0E131D?style=for-the-badge&logo=windows)

### [⬇️ Download for Windows](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest)

Free · No ads · Works offline

[Español](README.md) · **English**

<img src="docs/screenshots/panel.png" width="860" alt="SentinelHunter dashboard">

</div>

---

## What it does

Keyloggers and remote-access trojans don't announce themselves: they install silently, borrow the name of a Windows process and schedule themselves to run every time you turn on your PC. **SentinelHunter** inspects your computer for exactly those signs and explains, in plain language, what it found, why it's suspicious and what you can do about it.

It doesn't replace your antivirus — it complements it with a second opinion focused on spyware and persistence, the part that most often slips through.

> The interface is currently in Spanish. An English translation is on the roadmap.

## What it checks

| Area | What it looks for |
|---|---|
| **Running processes** | Programs impersonating Windows processes (`svchost.exe`, `lsass.exe`…) from fake folders, executables in temp or public folders, known keylogger and trojan names, double extensions (`invoice.pdf.exe`) and invisible characters. |
| **Hidden commands** | PowerShell, WScript, MSHTA or Rundll32 launched with encoded commands, hidden windows or downloads from the internet. |
| **Network connections** | Programs connected to ports used by trojans (Metasploit, DarkComet, njRAT, IRC) or listening as a backdoor. |
| **Windows startup** | Registry (Run and RunOnce), startup folders and non-Microsoft scheduled tasks. |
| **Digital signatures** | Verifies the signature of every suspicious file and automatically dismisses legitimate software from well-known vendors. Detects tampered signatures. |

## What you can do with each finding

- **Stop process** — closes the suspicious program and its child processes.
- **Quarantine** — moves the file to a safe vault where it can't run.
- **Remove from startup** — deletes the startup entry while keeping a backup.
- **Disable task** — disables the scheduled task without deleting it.
- **Trust** — if you know the program, it won't show up again.

**Everything is reversible.** From the *Quarantine* section you can restore any file, registry entry or task with one click.

<div align="center">
<img src="docs/screenshots/resultados.png" width="420" alt="Scan results">
<img src="docs/screenshots/cuarentena.png" width="420" alt="Quarantine">
</div>

### Also included

- **Reports** in HTML or JSON to save or share scan results.
- **History** of every scan.
- **Custom trusted publishers.**
- **Dark, light or automatic theme.**

## Installation

1. Download **`SentinelHunter-Setup-4.0.0.exe`** from [Releases](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest).
2. Run it and allow administrator access.
3. Click **Comenzar → Siguiente → Instalar**.

> **Seeing "Windows protected your PC"?**
> This is normal for new software from independent developers without a paid code-signing certificate. Click **More info → Run anyway**. You can verify the file against the SHA-256 checksum published with each release.

### Requirements

- Windows 10 or 11, 64-bit
- Administrator rights (needed to inspect every process and system startup)

## FAQ

**Is it an antivirus?**
No. It's a complementary scanner focused on keyloggers, remote-access trojans and persistence. Keep your antivirus enabled.

**Can it flag legitimate programs?**
It can happen with unsigned programs that behave unusually. That's why every finding explains its reason, nothing is removed without your confirmation and everything can be restored. If you know the program, mark it as *trusted*.

**Does it send my data anywhere?**
No. It works fully offline. Settings, history and quarantine stay on your PC in `%APPDATA%\SentinelHunter`.

**Why does it need administrator rights?**
Without them Windows hides the path of many processes and blocks changes to system startup. You can run it without them, but the scan will be limited.

## Feedback and bugs

Found a problem or a false positive? [Open a report here](https://github.com/AlejandroMayorca/SentinelHunter/issues/new/choose). If it helps you, give the repo a ⭐.

---

<div align="center">

Made by **zPcho** · © 2024-2026

</div>
