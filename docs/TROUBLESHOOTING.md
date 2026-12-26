# Troubleshooting

The toolkit scripts are not available here, so these notes cover general
Windows utility issues only. They do not establish that either toolkit version
uses the commands mentioned below. Avoid repeating a failed repair operation
without understanding its effects.

## PowerShell execution errors

- Confirm the script came from a verified project release and inspect it before
  running it.
- Do not disable or weaken execution policy globally. The intended launch
  procedure for V2 is unknown until its launcher and guide are available.
- If Windows reports that a script is blocked, stop and verify its origin
  rather than bypassing the warning.

## Administrator permission errors

Some Windows maintenance commands require elevation; others do not. Use an
administrator shell only when the verified operation requires it. If access is
denied unexpectedly, cancel and consult the exact command's official Windows
documentation rather than granting broader privileges.

## DISM failures

DISM is a Windows servicing utility; no claim is made that this toolkit runs it.
Record the exact error code, check Windows Update and servicing prerequisites
using Microsoft's current documentation, and avoid interrupting an active
servicing operation. Do not rerun repair commands blindly.

## SFC errors

System File Checker may require an elevated terminal and can report that it
could not perform the requested operation. Record the full message and consult
Microsoft's documentation for the installed Windows version. The toolkit's
use of SFC is unverified.

## CHKDSK problems

Check the target drive and exact options before scheduling or running a disk
check. Back up important data first; some repair modes can make changes and
may require a restart. No CHKDSK integration is verified.

## Network reset problems

Network resets can interrupt connectivity and change adapter configuration.
Save needed network settings and ensure you have another way to reconnect
before proceeding. No reset behavior is verified in the absent source.

## Winget errors

`winget` availability depends on Windows and App Installer configuration.
Check whether it is installed and use Microsoft's supported repair/update
guidance. Do not install packages from unknown sources to satisfy an
unverified toolkit dependency.

## Missing Windows utilities

First determine whether the utility is included with the relevant Windows
edition and available in the current environment. Do not substitute an
untrusted download. The toolkit's dependencies are currently unknown.

## Report generation errors

The expected report directory and format are unknown. Check the future
version-specific guide and the exact error before changing permissions or
creating directories. Redact personal, device, and network details before
sharing diagnostic output.
