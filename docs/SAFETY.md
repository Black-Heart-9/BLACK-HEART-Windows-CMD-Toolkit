# Safety

These packages run local Windows commands. Source inspection found no telemetry/upload code and no commands to disable Defender, Firewall, UAC, Windows Update, or other security controls. That does not make every menu item read-only or risk-free.

## System repair and disk scans

- SFC and DISM may repair protected Windows files or the component store. Back up important data first, read the output, and allow servicing operations to complete.
- V1 runs `chkdsk C: /scan`; V2 runs `/scan` on a validated selected drive after confirmation. The source does not request `/r` or a forced reboot, but do not assume any disk check is a substitute for a backup or hardware diagnostics.
- Command failures are not consistently checked. A “finished” message or created report can coexist with a Windows command error.

## Network configuration

Both versions can reset Winsock and TCP/IP. V1 asks Y/N and V2 requires typing `YES`. This can interrupt connectivity and affect VPNs, static IPs, custom DNS, virtual adapters, and managed/enterprise configurations. Record custom settings and ensure you have a way to restore connectivity before proceeding; restart may be needed.

## V2 temporary-file cleanup

V2 option 19 estimates immediate item sizes, then requires exact `YES` before recursively attempting to remove children in the user TEMP folder and `%WINDIR%\Temp`. The estimate can undercount nested files and the script does not preview every file. Applications may use temporary data; close applications and do not approve cleanup if you need to preserve data there. Locked or inaccessible items are silently skipped.

## Updates and restore points

Both versions can run `winget upgrade --all` after confirmation. Review the available upgrades first; installers can change applications or ask their own questions. A restore point is not a full backup, may be unavailable when System Protection is disabled, and V2 reports that creation can fail.

## Administrator access and PowerShell

V1 requests UAC elevation before showing any menu, including report-only choices. V2 does not elevate automatically; use elevation only for operations that require it (including repairs and network/restore operations). Its BAT launcher passes `-ExecutionPolicy Bypass` only to the launched Windows PowerShell process; do not change the persistent machine policy to run the package.

## Diagnostic privacy

The scripts write reports locally under `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports`; no upload behavior was found. Output can include usernames, computer names, IPs, network routes, Wi-Fi profile names, MAC addresses, hardware serials, installed software, process paths, and event messages. Review and redact reports before sharing.

## Backups and cleanup

Back up irreplaceable files before repairs or configuration changes. A restore point does not replace a separate backup. V1 source does not delete user files; V2 includes only the explicitly confirmed TEMP cleanup described above, but its recursive scope still deserves careful review.

Run either package only on a device you own or are authorized to maintain. Verify that the downloaded asset's SHA-256 matches the value in the [version manifest](../downloads/VERSION-MANIFEST.md).
