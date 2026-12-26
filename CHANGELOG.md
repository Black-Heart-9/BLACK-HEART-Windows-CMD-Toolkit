# Changelog

Toolkit behavior below is summarized from the original source files and included guides. Source inspection and archive validation are not equivalent to a Windows runtime test.

## V2.0.0 — Original V2 package

- Expanded batch launcher + Windows PowerShell toolkit with 26 menu choices.
- Added dashboard; system/hardware/storage/driver/security/startup/process/application inventories; event/crash/WHEA analysis; network and repair tools; battery, restore-point, SHA-256, winget, TEMP cleanup, and HTML report options.
- Published original ZIP as a V2.0.0 GitHub Release asset. See [V2 release notes](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0).

## V1.0.0 — Original V1 package

- Batch-file toolkit with 14 menu choices for system reports, SFC/DISM, CHKDSK, network diagnostics/reset, battery, driver and event reports, winget, and built-in Windows tools.
- Published original ZIP as a V1.0.0 GitHub Release asset. See [V1 release notes](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0).

## Repository improvements

- Added the original V1 and V2 ZIP packages to `downloads/` without repackaging or modifying them.
- Verified ZIP CRC integrity, extracted copies to temporary review directories, inspected the complete source and included guides, and calculated SHA-256 digests.
- Published both original archives as release assets and verified the downloaded release assets match the repository ZIPs byte-for-byte.
- Reworked the main README and version-specific installation, feature, safety, troubleshooting, and menu documentation from the actual package contents.
- Added actual release/download links and the version/checksum manifest.

## Known source limitations

- V1 elevates the entire session, hard-codes its CHKDSK option to C:, and does not consistently check Windows command exit codes.
- V2 TEMP cleanup recursively attempts to remove TEMP folder contents after confirmation; the size estimate may undercount nested files.
- V2's report/error handling can leave partial reports without a prominent failure message.
- No Windows runtime test is claimed.
