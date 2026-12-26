# Safety

The V1/V2 scripts are not present, so this guidance cannot characterize their
actual operations. Do not run an unverified package based only on its filename
or a third-party description.

## System repair risks

Repair utilities can alter protected system files, require a restart, or fail
partway through. Read the official documentation for each command and preserve
important files before attempting system repair. Never interrupt a system
servicing operation without understanding the consequences.

## Network changes

Network reset or adapter changes may disconnect the computer, remove custom
settings, or require reconfiguration. Record relevant settings and ensure you
have a recovery path before making changes.

## Restore points and backups

Back up important personal data before maintenance. Where appropriate and
available, create a restore point using Windows' normal controls. A restore
point is not a substitute for a separate backup.

## Temporary-file cleanup

Cleanup can remove data an application still needs or files that are difficult
to recover. Do not approve broad deletion without understanding the exact paths
and scope. No TEMP cleanup behavior is verified for this toolkit.

## Diagnostic privacy

Reports may reveal usernames, device identifiers, network configuration,
installed software, file paths, or other private information. Review and redact
reports before sharing them publicly.

## Administrator privileges

Administrator access increases the impact of mistakes and malicious code.
Prefer a standard user session; elevate only for a specific, understood
operation documented by a verified release. Do not disable Defender, Firewall,
UAC, Windows Update, or other security controls to run a toolkit.
