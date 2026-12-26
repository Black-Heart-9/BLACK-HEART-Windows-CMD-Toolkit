# Verified feature inventory

This inventory is based on the BAT/PowerShell files and `README_GUIDE.md` files extracted from the original ZIPs. It describes source behavior, not a claim that every command was runtime-tested on Windows.

## Diagnostics and reporting

| Capability | V1 | V2 |
| --- | --- | --- |
| System overview | `systeminfo`, computer/user and processor environment, disk space | OS/computer, CPU, memory modules, disks/volumes, BIOS, GPU |
| Live dashboard | — | CPU load, memory, uptime, fixed-drive space |
| Hardware | — | CPU/GPU/RAM/disk/battery/USB inventory |
| Storage status | — | Physical disk status and volume space |
| Network | IP config, routes, DNS, ping, connections, Wi-Fi interface | IP/Wi-Fi/profile names, routes, DNS, ping, HTTPS, TCP connections, adapters |
| Events and crashes | Recent System warnings/errors/critical events (7 days, max 100) | System/Application events, WHEA events, minidump/MEMORY.DMP inventory (1–90 days) |
| Security posture | — | Defender, Firewall profiles, BitLocker (if cmdlet exists), recent hotfixes |
| Other inventories | Verbose driver query | Signed drivers, startup commands/folders, top processes, installed apps |
| Reports | Session log, selected TXT/HTML reports | Timestamped TXT/HTML reports and session log |

## Repair, cleanup, and utilities

- **SFC:** both versions run `sfc /scannow`.
- **DISM:** V1 offers confirmed `RestoreHealth`; V2 offers `ScanHealth` and confirmed `RestoreHealth`.
- **CHKDSK:** V1 runs `/scan` on C:; V2 validates a user-selected drive and asks for confirmation before `/scan`.
- **Network:** both can flush DNS and reset Winsock/TCP/IP after confirmation; both include diagnostic reporting.
- **Updates:** both offer optional `winget` upgrade listing and can run `winget upgrade --all` after confirmation.
- **Battery:** both invoke `powercfg /batteryreport` and open the HTML report if generated.
- **Windows tools:** both open built-in troubleshooting/monitoring utilities; V2 additionally opens Event Viewer.
- **V2-only utilities:** TEMP cleanup with exact-YES confirmation, System Restore point request, SHA-256 file hash display, and combined HTML technician report.

## Version differences

| Attribute | V1 | V2 |
| --- | --- | --- |
| Files in original ZIP | One BAT + guide | BAT launcher + PS1 engine + guide |
| Menu choices (excluding exit) | 14 | 26 |
| Supported systems in included guide | Windows 10/11 | Windows 10/11 |
| PowerShell | Used for a few helper/report commands | Windows PowerShell 5.1 engine |
| Elevation | Automatically requests administrator rights at startup | Does not self-elevate; selected operations may need administrator rights |
| Third-party dependencies | None declared | None declared |
| Report folder | `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` | Same |

## Shared design and limitations

The inspected source runs local Windows commands and writes local reports; no upload/telemetry operation was found. Neither version's source disables Defender, Firewall, UAC, Windows Update, or other security controls. Both collect information that can be sensitive. Command errors and report-generation failures are not consistently surfaced; see [Troubleshooting](TROUBLESHOOTING.md) and [Safety](SAFETY.md).
