# Troubleshooting

Start with the exact message printed by Windows, and note the toolkit version and menu option. Do not repeatedly run repair, cleanup, or network-reset commands without understanding the previous result.

## Download, extraction, or launcher errors

- If a ZIP checksum differs from the published value, do not run it; download the same asset again from the [release page](../downloads/VERSION-MANIFEST.md).
- Extract the archive fully before launching. V2's BAT and PS1 must remain together.
- V1 asks for UAC elevation at startup. If you decline, it exits.
- V2's BAT expects Windows PowerShell at `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`. If it reports PowerShell missing, confirm the supported Windows installation and that the package is fully extracted.
- V2 launches the included PS1 using a process-scoped execution-policy bypass. Run the BAT rather than manually weakening the machine-wide PowerShell policy. If organizational policy blocks scripts, contact the administrator.

## Administrator permission errors

V1 requests administrator rights for the entire session. V2 does not automatically elevate. For V2 SFC/DISM repair, network reset, and restore-point creation, exit and start the BAT with **Run as administrator** if Windows reports access denied. Do not elevate solely for a report if it works without elevation.

## DISM failures

V1 runs `DISM /Online /Cleanup-Image /RestoreHealth` after confirmation. V2 can run `ScanHealth` and confirmed `RestoreHealth`. Record the full exit/output and error code. Repair may need Windows Update or a matching repair source; preserve a backup and let active servicing complete. Do not claim success from the toolkit's generic “finished” message alone.

## SFC errors

Both versions run `sfc /scannow`. It may take time and may report that it could not repair some files. Keep the full console output and consult Microsoft's guidance for the Windows version; the V1 session log does not capture the complete SFC output. Avoid interrupting the scan.

## CHKDSK problems

V1 is fixed to `C:` and runs `chkdsk C: /scan`. V2 asks for one drive letter, checks that the drive exists, then runs `chkdsk X: /scan` after confirmation. Confirm the intended drive and review Windows' output. The menu does not use `/r` or request a forced reboot.

## Network diagnostics and reset

Run the diagnostic report before changing network settings. A reset can disrupt VPNs, static IPs, custom DNS, virtual adapters, or managed networks. Save custom settings first. After reset, restart if advised and reconnect/reconfigure the adapter. If connectivity remains unavailable, use Windows network settings or your network administrator; do not assume resetting fixes every DNS or router problem.

## Winget errors

Both versions check for `winget` and offer the all-upgrade operation after confirmation. If it is unavailable, skip that option or update App Installer through Microsoft Store. Review `winget upgrade` output before approving `winget upgrade --all`; each app installer may have its own prompts or failures.

## Missing Windows utilities or incomplete reports

Battery reporting requires supported battery hardware. BitLocker commands may be absent on some editions; the V2 security report checks for the cmdlet. Hardware/disk status also depends on drivers and device support. Some PowerShell report commands emit non-terminating errors or suppress event-query errors, so a report can be partial without a prominent failure message.

## Report generation and paths

Both scripts assume `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports` exists or can be created. Confirm the profile Desktop folder is available and writable. V1's timestamp helper and report commands are not checked consistently; V2 can continue after directory or cmdlet errors. Inspect the console and output file rather than assuming a saved report is complete.

Reports contain potentially sensitive details. Redact personal, network, serial-number, process-path, and event data before sharing.
