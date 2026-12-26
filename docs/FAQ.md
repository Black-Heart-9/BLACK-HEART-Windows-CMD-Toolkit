# FAQ

## Which version is newest?

V2.0.0 is the latest supplied package. V1.0.0 is retained as the original simpler batch toolkit.

## Where can I download them?

Use the official [V1 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0) or [V2 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0). Each published release has the corresponding original ZIP under **Assets**. Verify its SHA-256 using the [manifest](../downloads/VERSION-MANIFEST.md).

## Which Windows versions are supported?

Both included `README_GUIDE.md` files specify Windows 10 and Windows 11. These packages were source-inspected and archive-checked; this does not mean every menu option was runtime-tested on every Windows edition.

## Do I need administrator access?

V1 requests UAC elevation before showing any menu. V2 does not automatically elevate; read-only reports can run as a standard user, while SFC/DISM repair, network reset, and restore-point operations may need administrator access.

## Does V2 need PowerShell 7?

No. The included V2 guide specifies Windows PowerShell 5.1, and its BAT launcher invokes the Windows PowerShell executable.

## Where are reports saved?

Both versions use `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports`. The source assumes the profile Desktop path is available and writable.

## Does the toolkit upload reports?

No upload/telemetry behavior was found in the inspected scripts. Reports are written locally, but can include personal, network, hardware, event, and software details. Review them before sharing.

## Is V2 TEMP cleanup harmless?

It is a confirmed, optional operation limited to user and Windows TEMP roots, but it recursively attempts to remove eligible contents and does not preview every file. Its size estimate may undercount nested files. Read [Safety](SAFETY.md) before approving it.

## Is the repository licensed for reuse?

No license is declared. Do not assume permission to reuse or redistribute the scripts or packages.

## How do I report a security issue?

Follow [SECURITY.md](../SECURITY.md). Do not publish sensitive details in a public issue.
