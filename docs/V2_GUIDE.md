# V2 guide

V2 is the expanded edition. Its original ZIP contains `BLACKHEART_WINDOWS_TOOLKIT.bat`, `BLACKHEART_TOOLKIT_V2.ps1`, and `README_GUIDE.md`. The package guide specifies Windows 10/11 and Windows PowerShell 5.1.

## Launch and reports

Keep the BAT and PS1 together after extracting. Run `BLACKHEART_WINDOWS_TOOLKIT.bat`; it starts the Windows PowerShell 5.1 engine with a process-scoped execution-policy bypass. The launcher does not elevate itself. Read-only reports can be run as a standard user, although Windows may restrict some data. Repair, network, and restore-point operations may need administrator rights.

Reports and the session log are written under `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports`. Most report menu items create timestamped text files; option 25 creates and opens a combined HTML report. Reports can include sensitive device, account, network, serial-number, event, and software information.

## Menu options

| Choice | Operation | What the source does |
| --- | --- | --- |
| 1 | Live system dashboard | Displays Windows/build, uptime, CPU name/load, memory use, and fixed-drive free/used space. |
| 2 | System overview | Reports Windows/computer, CPU, memory modules, disks, logical volumes, BIOS, and GPU information. |
| 3 | Hardware inventory | Reports CPU, GPU, RAM, disk models/serials, battery, and present USB devices. |
| 4 | Storage health | Reports Windows physical-disk health/status, disk details, and volume space. |
| 5 | SFC system-file repair | Requires administrator role and runs `sfc.exe /scannow`. |
| 6 | DISM component-store scan | Requires administrator role and runs DISM `ScanHealth`. |
| 7 | DISM RestoreHealth | Requires administrator role and asks for exact `YES` confirmation before repair. |
| 8 | CHKDSK online scan | Requests a drive letter, validates the letter and drive path, asks for `YES`, then runs `chkdsk X: /scan`. |
| 9 | Network diagnostics | Reports IP configuration, Wi-Fi interface and profile names, routes, DNS, ping, HTTPS connectivity, established TCP connections, and adapters. |
| 10 | Flush DNS | Runs `ipconfig /flushdns`; there is no separate confirmation prompt. |
| 11 | Network reset | Warns about VPN/static-IP/DNS/virtual-adapter effects, asks for exact `YES`, then runs Winsock and TCP/IP resets. |
| 12 | Battery health report | Runs `powercfg /batteryreport`, saves an HTML report, and opens it if created. |
| 13 | Driver inventory | Exports signed Plug-and-Play driver name, manufacturer, version, date, and INF details. |
| 14 | Windows errors / crash analysis | Prompts for 1–90 days (defaults to 7), exports System/Application warning/error/critical events, dump-file inventory, and WHEA events. |
| 15 | Security status | Reports Defender status, Firewall profiles, BitLocker status when the cmdlet exists, and recent hotfixes. It does not change security settings. |
| 16 | Startup inventory | Reports startup commands and entries in user/common Startup folders. |
| 17 | Process inventory | Reports up to 60 processes sorted by CPU with memory use and process path where available. |
| 18 | Installed applications | Reads uninstall registry entries for 64-bit, 32-bit, and current-user app inventories. |
| 19 | TEMP cleanup | Estimates immediate item sizes, then requires exact `YES` before recursively attempting to remove children in user and Windows TEMP folders. |
| 20 | Create restore point | Requires exact `YES` and requests a `BLACK HEART Toolkit` restore point if System Protection permits it. |
| 21 | SHA-256 file checker | Prompts for a path and displays the SHA-256 hash of an existing file; it does not upload the file. |
| 22 | Winget update manager | Lists upgrades; after exact `YES`, runs `winget upgrade --all`. |
| 23 | Built-in diagnostic tools | Opens Troubleshoot settings, Reliability Monitor, Resource Monitor, Task Manager, and Event Viewer. |
| 24 | Reports folder | Opens the reports directory in Explorer. |
| 25 | Combined HTML technician report | Creates and opens an HTML report with basic OS/CPU/disk information and recent System warnings/errors. |
| 26 | Help / safety | Displays usage, backup, repair, network, cleanup, and privacy reminders. |
| 0 | Exit | Logs the close message and returns from the menu. |

Invalid input displays a message and returns to the menu.

## Requirements

The included guide specifies Windows 10/11 and Windows PowerShell 5.1. The BAT launcher requires the Windows PowerShell executable at its standard system path. Built-in Windows cmdlets/utilities provide the other functions. `winget` is optional and is needed only for menu option 22; the source has no declared third-party dependency.

## Safety and known limitations

- Option 19 recursively removes TEMP folder contents after confirmation. The size estimate only sums immediate child item lengths and can undercount nested data; it does not preview every file. Do not approve cleanup if you need to preserve temporary data.
- Network reset may break connectivity or custom settings and generally needs a restart.
- SFC/DISM and restore point creation can alter system state. Back up important files before repair.
- Several report commands use PowerShell's non-terminating error behavior or suppress event-query errors. A partial report can be saved without a prominent failure message.
- Report folder creation assumes the profile Desktop path is writable.
- No sensor values unavailable from Windows are fabricated; disk and hardware fields depend on device/driver support.
- The source contains no report upload operation and does not disable Defender, Firewall, UAC, Windows Update, or other security controls.

The original ZIP is available from the [V2.0.0 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0). See [Installation](INSTALLATION.md) and [Safety](SAFETY.md).
