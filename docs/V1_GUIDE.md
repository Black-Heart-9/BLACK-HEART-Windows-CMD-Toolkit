# V1 guide

V1 is the original batch-file version. Its archive contains `BLACKHEART_WINDOWS_TOOLKIT.bat` and this version's `README_GUIDE.md`. The included guide specifies Windows 10 and Windows 11.

## Launch and reports

Run the BAT from the extracted folder. It requests UAC administrator elevation before displaying the menu, so every option runs in that elevated session. If elevation is declined, the launcher exits.

The script creates `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` and a timestamped `session_<timestamp>.log`. Some reports are appended to that log; other options save separate `.txt` or `.html` files. The code does not capture every command's full output or consistently check command exit codes. Review all reports before sharing.

## Menu options

| Choice | Operation | What the source does |
| --- | --- | --- |
| 1 | System overview report | Appends date/time, `systeminfo`, hostname, current user, processor environment values, and fixed-drive space to the session log. |
| 2 | SFC system-file scan | Runs `sfc /scannow` and shows its output in the console. The log records start and finish messages, not the complete scan output. |
| 3 | DISM component image repair | Asks Y/N, then runs `DISM /Online /Cleanup-Image /RestoreHealth`. Internet access may be needed. |
| 4 | Disk scan | Runs `chkdsk C: /scan` on C: only; no forced reboot is requested. |
| 5 | Network diagnostics | Appends `ipconfig /all`, route table, DNS lookup, pings to `1.1.1.1` and `microsoft.com`, active connections, and Wi-Fi interface details to the session log. |
| 6 | Flush DNS | Runs `ipconfig /flushdns`; this clears the local DNS resolver cache. |
| 7 | Full network reset | Asks Y/N, then runs `netsh winsock reset` and `netsh int ip reset`. A restart is usually needed; VPN, static-IP, DNS, virtual-adapter, or managed-network configuration may be affected. |
| 8 | Battery health report | Runs `powercfg /batteryreport`, saves a timestamped HTML file, and opens it if created. |
| 9 | Driver inventory | Saves verbose `driverquery` output to `drivers_<timestamp>.txt`. |
| 10 | Recent system errors | Exports up to 100 System log critical/error/warning events from the last 7 days to `system_errors_<timestamp>.txt`. |
| 11 | Windows/app update check | Checks `winget` availability and lists upgrades. After Y/N confirmation, it can run `winget upgrade --all`. |
| 12 | Built-in troubleshooting tools | Opens Windows Troubleshoot settings, Reliability Monitor, Resource Monitor, and Task Manager. |
| 13 | Open report folder | Opens the report directory in Explorer. |
| 14 | About / safety notes | Displays reminders about backups, repairs, network changes, and report privacy. |
| 0 | Exit | Writes a close message to the session log and exits. |

Any other input shows an invalid-choice message and returns to the menu.

## Requirements and behavior

The package guide names Windows 10/11. The BAT relies on Windows CMD and Windows built-ins and invokes Windows PowerShell for timestamps, reports, and self-elevation. `winget` is optional. No third-party dependency is declared.

The script elevates the entire session, even for report-only actions. Elevation uses a PowerShell `Start-Process -Verb RunAs` call with a process-only execution-policy bypass; it does not persistently change the machine execution policy.

## Safety and limitations

- DISM repair, the network reset, and `winget upgrade --all` have a confirmation prompt. SFC, CHKDSK, DNS flush, and reports run immediately after selecting the menu item.
- CHKDSK is fixed to C: in the menu; the guide suggests using a separate elevated terminal to scan another drive.
- The default report path assumes `%USERPROFILE%\Desktop` exists and is writable.
- Command failures are not consistently checked. A “finished” log entry does not prove that the underlying Windows command succeeded; read its output and inspect the relevant Windows logs.
- Diagnostic output can include account names, machine details, IP/network configuration, and installed software. Redact before sharing.
- The source's About screen says it does not disable Defender, Firewall, UAC, Windows Update, security controls, or delete user files.

The original ZIP is available from the [V1.0.0 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0). See [Installation](INSTALLATION.md) and [Safety](SAFETY.md).
