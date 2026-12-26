# BLACK HEART Windows CMD Toolkit

**Windows diagnostics, maintenance, and technician reports from a guided command-line menu.**

BLACK HEART Windows CMD Toolkit is distributed as two original Windows packages. V1 is a single batch-file toolkit; V2 adds a batch launcher and a Windows PowerShell engine with a broader set of reports and utilities. Both packages use Windows-provided commands and save reports locally.

## Download

V2 is the latest supplied version. Each link below points to a published GitHub Release and its actual ZIP asset.

| Version | Download package | Release notes |
| --- | --- | --- |
| **V1.0.0** | [Download V1 ZIP](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v1.0.0/BLACKHEART_Windows_CMD_Toolkit.zip) | [V1 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0) |
| **V2.0.0 — Latest** | [Download V2 ZIP](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v2.0.0/BLACKHEART_Windows_Toolkit_V2.zip) | [V2 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0) |

Verify the ZIP checksum after downloading; hashes are listed in the [version manifest](downloads/VERSION-MANIFEST.md) and each release description. Read the matching version guide before running the launcher.

## Features

| Category | V1 | V2 |
| --- | --- | --- |
| System information | System overview, disk space | Live dashboard; system, hardware, storage, and volume reports |
| Repair and disk | SFC, confirmed DISM repair, CHKDSK `/scan` on C: | SFC, DISM scan/repair, CHKDSK `/scan` on selected drive |
| Network | Diagnostics, DNS flush, confirmed Winsock/TCP/IP reset | IP/Wi-Fi/DNS/connectivity report, DNS flush, confirmed network reset |
| Reports and tools | Battery, driver, recent System-event reports; Windows built-in tools | Battery, drivers, crash/WHEA, security, startup, process, app, HTML reports; Windows built-in tools |
| Other | Optional winget upgrade check and confirmed all-upgrade | Confirmed TEMP cleanup, restore-point request, SHA-256 file hash, optional winget upgrades |

See the detailed [V1 guide](docs/V1_GUIDE.md), [V2 guide](docs/V2_GUIDE.md), and [feature inventory](docs/FEATURES.md) for exact menu behavior and limitations.

## V1 vs V2

| | V1.0.0 | V2.0.0 |
| --- | --- | --- |
| Package contents | `BLACKHEART_WINDOWS_TOOLKIT.bat`, `README_GUIDE.md` | BAT launcher, `BLACKHEART_TOOLKIT_V2.ps1`, `README_GUIDE.md` |
| Menu | 14 options plus exit | 26 options plus exit |
| Supported Windows | Windows 10 and Windows 11 (included guide) | Windows 10 and Windows 11 (included guide) |
| PowerShell | Used by some reporting/elevation commands | Windows PowerShell 5.1 engine |
| Elevation | Launcher requests administrator access before displaying the menu | Does not self-elevate; read-only reports can run as a standard user, some operations need elevation |
| Report location | `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` | `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` |
| Notable difference | Fixed C: online scan; simpler reports | Adds hardware/security inventories, event/crash analysis, TEMP cleanup, restore-point request, hash checker, HTML report |

## Requirements

- Windows 10 or Windows 11, as stated by the included package guides.
- Windows Command Prompt and built-in Windows utilities.
- **V1:** administrator approval is requested automatically at launch. Windows PowerShell is used for timestamps and some reports. `winget` is optional.
- **V2:** Windows PowerShell 5.1 is launched by the BAT file. SFC/DISM repair, network reset, and restore-point creation may require running the launcher elevated. `winget` is optional.
- The package guides declare no third-party dependencies. Availability of individual Windows cmdlets and `winget` can vary by edition and installation.

## Installation and quick start

1. Choose [V1](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0) or [V2](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0).
2. In that release's **Assets** section, download the ZIP named for the version.
3. Verify its SHA-256 against the [published manifest](downloads/VERSION-MANIFEST.md).
4. Extract the ZIP to a normal folder; do not run it inside the archive preview.
5. Read the version's included `README_GUIDE.md`.
6. Run `BLACKHEART_WINDOWS_TOOLKIT.bat` and use the numbered menu.

V1 requests UAC administrator permission automatically. V2 does not automatically elevate; use **Run as administrator** only when choosing an operation that needs it. Neither launcher requires a separate manual PowerShell command.

Full steps are in [Installation](docs/INSTALLATION.md). Both versions save reports under `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` (the package code assumes the Desktop folder is available there).

## Safety and privacy

These are system-maintenance tools, not read-only in every menu. SFC/DISM may repair Windows components; network reset changes Winsock/TCP/IP configuration; winget can update multiple applications; and V2 TEMP cleanup recursively removes eligible items from the user and Windows TEMP folders after an explicit `YES`. Read the prompts, back up important data, and do not run an operation whose effects you do not understand.

V1 requests administrator access for its entire session. V2 leaves the choice of elevation to the user. Reports remain local according to the inspected source, but can include usernames, IP/network data, hardware serial numbers, installed software, and event messages. Review and redact reports before sharing. Neither source contains commands to disable Defender, Firewall, UAC, Windows Update, or other security controls.

See [Safety](docs/SAFETY.md) for operation-specific cautions.

## Troubleshooting

- If V1's UAC prompt is declined, the toolkit exits; relaunch the BAT and approve only if you intend to use it.
- If V2 reports an access-denied error for repair, network, or restore-point operations, close it and relaunch the BAT as administrator for that operation.
- If `winget` is missing, skip the update option or install/update Microsoft's App Installer through Windows; `winget` is not required for other menus.
- Some reports can be incomplete when Windows blocks a cmdlet or event-log query. V2 does not convert every non-terminating PowerShell error into a clear failed-report state.
- A battery report requires a supported battery. Hardware health fields depend on the device, Windows version, and driver.
- Network reset may require a restart and reconnecting VPN, static-IP, DNS, or virtual-adapter settings.

See [Troubleshooting](docs/TROUBLESHOOTING.md) for more detail.

## Documentation

- [Installation](docs/INSTALLATION.md)
- [General user guide](docs/USER_GUIDE.md)
- [V1 guide](docs/V1_GUIDE.md)
- [V2 guide](docs/V2_GUIDE.md)
- [Verified feature inventory](docs/FEATURES.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Safety](docs/SAFETY.md)
- [FAQ](docs/FAQ.md)
- [Version and download manifest](downloads/VERSION-MANIFEST.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)

## Frequently asked questions

**Which version should I choose?** V2 is the latest supplied package and has more report and maintenance options. V1 is the simpler batch-only menu. Review the comparison above and the matching guide.

**Does V2 require PowerShell 7?** No. Its included guide specifies Windows PowerShell 5.1, which is the Windows inbox version.

**Do these tools upload reports?** No upload behavior was found in the inspected scripts. Reports are written to the local reports folder; check them before sharing.

**Is this toolkit licensed for reuse?** No license is declared in this repository. Do not assume reuse or redistribution permission.

More answers are in the [FAQ](docs/FAQ.md).

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. Report security issues using the private-reporting guidance in [SECURITY.md](SECURITY.md); do not post sensitive data in a public issue.

## Releases, checksums, and license

The published assets are the original ZIP files stored in `downloads/`; they were checked for ZIP integrity and the release downloads were compared byte-for-byte with those repository files. Their SHA-256 checksums are:

- V1: `40ec6500d38d6d5fc6c490f11706294242ea263b721865ff40636c72fa428687`
- V2: `c4c467d543beb0af655b3291e5784b1cde387d3389c63e7da752054dab9f11c7`

No license has been declared. GitHub Releases: [V1.0.0](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0) · [V2.0.0](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0) (latest).
